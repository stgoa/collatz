// Compile with a C++17 compiler. The Python driver records and checks the output.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using Word = std::uint64_t;
constexpr int infinity_clock = 65535;
constexpr int jump_bits = 8;
constexpr int table_size = 1 << jump_bits;
using Table = std::array<Word, table_size>;
Table slopes, offsets;

Word step(Word x, int d) {
    if (!(x & 1)) return x/2;
    if (x > (std::numeric_limits<Word>::max()-d)/3)
        throw std::overflow_error("shortcut overflow");
    return (3*x+d)/2;
}
void prepare_jumps() {
    for (int r=0; r<table_size; ++r) {
        Word z=r, slope=1;
        for (int i=0; i<jump_bits; ++i) {
            if (z&1) slope*=3;
            z=step(z,1);
        }
        slopes[r]=slope;
        offsets[r]=z;
    }
}
Word jump(Word x) {
    auto r=x % table_size, q=x >> jump_bits;
    if (q>(std::numeric_limits<Word>::max()-offsets[r])/slopes[r])
        throw std::overflow_error("jump overflow");
    return slopes[r]*q+offsets[r];
}
Word advance(Word x,int t) {
    while (t>=jump_bits) { x=jump(x); t-=jump_bits; }
    while (t-->0) x=step(x,1);
    return x;
}

struct Arm {
    std::vector<int> clocks;
    std::vector<Word> sites;
    int first_one=infinity_clock;
    std::unordered_map<Word,int> firsts;
};

void make_arm(Arm& arm, Word x, const std::vector<int>& widths, int d, bool literal) {
    std::fill(arm.clocks.begin(),arm.clocks.end(),infinity_clock);
    arm.first_one=infinity_clock;
    std::fill(arm.sites.begin(),arm.sites.end(),0);
    int t=0;
    if (!literal) {
        // Every skipped intermediate state is larger than the requested cutoff.
        for (int i=int(widths.size())-1; i>=-1; --i) {
            const Word cutoff=i<0 ? 1 : Word(1)<<widths[i];
            while (x>cutoff) {
                if (t>=infinity_clock-jump_bits) throw std::runtime_error("clock overflow");
                if (x>(cutoff<<jump_bits)) { x=jump(x); t+=jump_bits; }
                else { x=step(x,1); ++t; }
            }
            if (i<0) arm.first_one=t;
            else { arm.clocks[i]=t; arm.sites[i]=x; }
        }
        return;
    }
    arm.firsts.clear();
    while (arm.firsts.emplace(x,t).second) {
        if (t>=infinity_clock-1) throw std::runtime_error("unverified cycle or clock overflow");
        for (std::size_t i=0;i<widths.size();++i)
            if (x<=(Word(1)<<widths[i]) && arm.clocks[i]==infinity_clock) {
                arm.clocks[i]=t; arm.sites[i]=x;
            }
        x=step(x,d);
        ++t;
    }
}
bool miss(Word n, const Arm& left, const Arm& right, int budget, bool literal) {
    if (literal) {
        for (const auto& entry:left.firsts) {
            if (entry.second>budget) continue;
            auto it=right.firsts.find(entry.first);
            if (it!=right.firsts.end() && it->second<=budget) return false;
        }
        return true;
    }
    int a=left.first_one, b=right.first_one;
    if (std::max(a,b)<=budget) return false;
    int lag=std::abs(a-b);
    if (lag>budget) return true;
    Word slow=n+(b>a), fast=n+(a>=b);
    return advance(slow,budget)!=advance(fast,budget-lag);
}

struct Counts {
    Word n[2]={},witness[2]={};
    void add(Word seed,bool label) {
        ++n[label]; if (!witness[label]) witness[label]=seed;
    }
    void merge(const Counts& row) {
        for (int i=0;i<2;++i) {
            n[i]+=row.n[i];
            if (row.witness[i] && (!witness[i] || row.witness[i]<witness[i]))
                witness[i]=row.witness[i];
        }
    }
};
using CellMap=std::unordered_map<std::uint32_t,Counts>;
std::uint32_t pair_key(int a,int b) {
    return (std::uint32_t(a)<<16) | std::uint32_t(b);
}
struct Totals {
    Word members=0, misses=0, mixed=0, mixed_misses=0, errors=0;
    Word first_hit=0, first_miss=0, bin=0;
    int time0=0,time1=0;
    void add(const Counts& c,Word cell_bin,int a,int b) {
        members+=c.n[0]+c.n[1]; misses+=c.n[1];
        if (!c.n[0] || !c.n[1]) return;
        ++mixed; mixed_misses+=c.n[1]; errors+=std::min(c.n[0],c.n[1]);
        if (!first_miss || c.witness[1]<first_miss) {
            first_hit=c.witness[0]; first_miss=c.witness[1];
            bin=cell_bin; time0=a; time1=b;
        }
    }
};
struct Feature {
    int m;
    Word bin=0;
    CellMap full, cutoff;
    std::array<Totals,4> results{};
    // The enriched oracle risks use full clocks with both entries observed.
    // Store only variants differing from the first site pair outside its inline row.
    struct Variant { Word l=0,r=0; Counts counts; };
    struct Variants { Variant first; std::vector<Variant> more; };
    std::unordered_map<std::uint32_t,Variants> by_site;
    std::array<Word,3> enriched_errors{};
    void site_add(std::uint32_t key,Word l,Word r,Word n,bool f) {
        auto& v=by_site[key];
        if (v.first.l==0) {v.first.l=l;v.first.r=r;}
        if (v.first.l==l && v.first.r==r) {v.first.counts.add(n,f);return;}
        for (auto& a:v.more) if (a.l==l && a.r==r) {a.counts.add(n,f);return;}
        v.more.push_back(Variant{l,r,{}});
        v.more.back().counts.add(n,f);
    }
    void close_sites(std::uint32_t key) {
        const auto& v=by_site.at(key);
        std::map<Word,Counts> left,right;
        const auto one=[&](const Variant& a) {
            left[a.l].merge(a.counts);right[a.r].merge(a.counts);
            enriched_errors[2]+=std::min(a.counts.n[0],a.counts.n[1]);
        };
        one(v.first);
        for (const auto& a:v.more) one(a);
        for (const auto& p:left) enriched_errors[0]+=std::min(p.second.n[0],p.second.n[1]);
        for (const auto& p:right) enriched_errors[1]+=std::min(p.second.n[0],p.second.n[1]);
    }
    void flush(int k) {
        for (const auto& row:full) {
            const int a=row.first>>16,b=row.first&65535;
            results[0].add(row.second,bin,a,b);
            if (std::max(a,b)<=12*k-m/3) {
                results[2].add(row.second,bin,a,b);
                if (row.second.n[0] && row.second.n[1]) close_sites(row.first);
            }
            if (std::max(a,b)<=6*k) results[3].add(row.second,bin,a,b);
        }
        for (const auto& row:cutoff)
            results[1].add(row.second,bin,row.first>>16,row.first&65535);
        full.clear(); cutoff.clear(); by_site.clear();
    }
    void add(Word n,int a,int b,Word l,Word r,bool f,int k) {
        Word next=(n-(Word(1)<<k))>>(k-m);
        if (next!=bin) { flush(k); bin=next; }
        auto& cell=full[pair_key(a,b)];
        cell.add(n,f);
        int t=12*k-m/3;
        if (std::max(a,b)<=t) site_add(pair_key(a,b),l,r,n,f);
        auto& stopped=cutoff[pair_key(a<=t?a:infinity_clock,b<=t?b:infinity_clock)];
        stopped.add(n,f);
    }
};

int main(int argc,char** argv) {
    if (argc<5) throw std::invalid_argument("arguments: k d literal(0/1) one or more m");
    int k=std::stoi(argv[1]),d=std::stoi(argv[2]);
    bool literal=std::stoi(argv[3])!=0;
    if (k<3 || k>30 || (d!=1 && !literal) || d<1 || !(d&1))
        throw std::invalid_argument("unsupported rank/map/mode");
    std::vector<int> widths;
    for (int i=4;i<argc;++i) widths.push_back(std::stoi(argv[i]));
    std::sort(widths.begin(), widths.end());
    if (std::adjacent_find(widths.begin(),widths.end())!=widths.end() ||
        widths.front()<1 || widths.back()>k) throw std::invalid_argument("widths");
    std::vector<Feature> features;
    for (int m:widths) features.push_back(Feature{m});
    Arm left,right;
    left.clocks.resize(widths.size()); right.clocks.resize(widths.size());
    left.sites.resize(widths.size()); right.sites.resize(widths.size());
    prepare_jumps();
    const Word base=Word(1)<<k;
    make_arm(left,base,widths,d,literal);
    for (Word n=base;n<2*base;++n) {
        make_arm(right,n+1,widths,d,literal);
        if (miss(n,left,right,k,literal)) {
            bool late=miss(n,left,right,12*k,literal);
            for (std::size_t i=0;i<widths.size();++i)
                features[i].add(n,left.clocks[i],right.clocks[i],left.sites[i],right.sites[i],late,k);
        }
        std::swap(left,right);
    }
    for (auto& f:features) {
        f.flush(k);
        for (int i=0;i<4;++i) {
            const auto& z=f.results[i];
            std::cout<<k<<' '<<d<<' '<<f.m<<' '<<i<<' '<<z.members<<' '<<z.misses<<' '
                     <<z.mixed<<' '<<z.mixed_misses<<' '<<z.errors<<' '<<z.first_hit<<' '
                     <<z.first_miss<<' '<<z.bin<<' '<<z.time0<<' '<<z.time1;
            for (auto value:f.enriched_errors) std::cout<<' '<<(i==2 ? value : 0);
            std::cout<<'\n';
        }
    }
}
