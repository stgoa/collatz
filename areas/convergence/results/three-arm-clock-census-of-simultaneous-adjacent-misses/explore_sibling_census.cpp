#include <algorithm>
#include <array>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <stdexcept>
#include <string>
#ifdef __APPLE__
#include <pthread/qos.h>
#endif
#include <utility>
#include <vector>
using U = uint64_t;
using W = __uint128_t;
constexpr int JB = 12, CB = 22, SHARD = 27;
struct Aff {
    U a, b;
};
std::array<std::vector<Aff>, JB + 1> jumps;
std::vector<uint16_t> cache;
U step(U x) {
    if ((x & 1) && x > (UINT64_MAX - 1) / 3)
        throw std::overflow_error("literal step overflow");
    return x & 1 ? (3 * x + 1) / 2 : x / 2;
}
W wide_step(W x) {
    if ((x & 1) && x > (~W(0) - 1) / 3)
        throw std::overflow_error("128-bit step");
    return x & 1 ? (3 * x + 1) / 2 : x / 2;
}
inline U narrow_jump(U x, int b) {
    auto r = jumps[b][x & ((U(1) << b) - 1)];
    return r.a * (x >> b) + r.b;
}
W jump(W x, int b) {
    if (x < (W(1) << 55))
        return narrow_jump(U(x), b);
    auto r = jumps[b][U(x) & ((U(1) << b) - 1)];
    W q = x >> b;
    if (q > (~W(0) - r.b) / r.a)
        throw std::overflow_error("128-bit affine jump");
    return q * r.a + r.b;
}
W advance(W x, int j) {
    while (j >= JB) {
        x = jump(x, JB);
        j -= JB;
    }
    return j ? jump(x, j) : x;
}
// A 12-step jump from x >= 2^22 cannot visit 2 in its interior.
int depth(U x) {
    int t = 0;
    while (x >= cache.size()) {
        if (x >= (U(1) << 55)) {
            W y = x;
            do {
                y = jump(y, JB);
                t += JB;
                if (t > 20000)
                    throw std::runtime_error("depth unverified");
            } while (y >= (W(1) << 55));
            x = U(y);
        } else {
            x = narrow_jump(x, JB);
            t += JB;
            if (t > 20000)
                throw std::runtime_error("depth unverified");
        }
    }
    return t + cache[x];
}
void init() {
    for (int j = 1; j <= JB; ++j) {
        for (U r = 0; r < (U(1) << j); ++r) {
            U a = 1, b = r;
            for (int i = 0; i < j; ++i) {
                if (b & 1)
                    a *= 3;
                b = step(b);
            }
            jumps[j].push_back({a, b});
        }
    }
    cache.resize(U(1) << CB);
    cache[1] = 1;
    cache[2] = 0;
    for (U n = 3; n < cache.size(); ++n) {
        W x = n;
        int j = 0;
        while (x >= n) {
            if (x >= (1 << JB) + 2)
                x = jump(x, JB), j += JB;
            else
                x = wide_step(x), ++j;
            if (j > 20000)
                throw std::runtime_error("cache unresolved");
        }
        int t = j + cache[U(x)];
        if (t > 65535)
            throw std::overflow_error("cache depth");
        cache[n] = t;
    }
}
struct Site { U a,b,x; int d; std::vector<unsigned> owners; };
struct Prefix {
    int s;
    std::vector<Site> sites;
    std::vector<std::array<unsigned,3>> row;
    Prefix(int k): s(std::min(20,k-3)) {
        std::map<std::pair<U,U>,unsigned> dict;
        const unsigned size=1u<<s;
        row.resize(size);
        for(unsigned r=0;r<size;++r) {
            std::array<U,3> in={r,3ULL*r+2,r+1ULL};
            for(int i=0;i<3;++i) {
                U a=i==1?3:1,b=in[i];
                for(int t=0;t<s;++t) {if(b&1) a*=3; b=step(b);}
                auto ins=dict.emplace(std::make_pair(a,b),sites.size());
                if(ins.second) sites.push_back({a,b,0,0,{}});
                unsigned id=ins.first->second;
                row[r][i]=id;
                if(sites[id].owners.empty() || sites[id].owners.back()!=r)
                    sites[id].owners.push_back(r);
            }
        }
    }
};
// On the tree stopped at first 2, equal states have equal remaining depths.
bool met(U a,U b,int da,int db,int budget) {
    if(da<db) {std::swap(da,db);std::swap(a,b);}
    if(da<=budget) return true;
    int g=da-db;
    return g<=budget && advance(a,budget)==advance(b,budget-g);
}
int first(U a,U b,int da,int db,int lo) {
    int hi=std::max(da,db);
    while(lo<hi) {
        int mid=(lo+hi)/2;
        if(met(a,b,da,db,mid)) hi=mid;
        else lo=mid+1;
    }
    return lo;
}
struct Land { int at; U value; };
Land land(U n,U R) {
    int t=0;W x=n;
    while(x>R) {
        if(x>W(R)*(1<<JB)) { x=jump(x,JB); t+=JB; }
        else if(x>W(R)*64) { x=jump(x,6);t+=6; }
        else {x=wide_step(x);++t;}
        if(t>20000)throw std::runtime_error("unresolved first landing");
    }
    return {t,U(x)};
}
constexpr int MAXH=20000;
struct Bucket {
    std::vector<U> bins=std::vector<U>(2*MAXH+1);
    int low=MAXH,high=-MAXH;
    void add(int64_t v) {
        if(v< -MAXH||v>MAXH)throw std::runtime_error("unexpected histogram value");
        int i=int(v);
        low=std::min(low,i); high=std::max(high,i); bins[MAXH+i]++;
    }
};
// Every histogram counts the same full-shell double-miss population.
enum Metric {
    DeadlineDifference, LaterExcess, OuterMeeting, CenterLow, LeftLow, RightLow,
    CenterMinusBoth, BeforeTwoMask, FourStepArrival, FourStepTail, FourStepDeadline,
    SevenStepArrival, SevenStepDeadline, Fork20, Stage, FourStepStage, SevenStepStage,
    MetricCount
};
const char* names[MetricCount] = {
    "left_minus_right_M", "max_sibling_M_minus_12k", "outer_M", "center_first_low_clock",
    "left_first_low_clock", "right_first_low_clock", "center_minus_later_outer_first_low",
    "which_arms_at_1_by_6k", "fourstep_center_minus_outer_low_clock",
    "fourstep_center_minus_outer_postlow_tail", "fourstep_signed_deadline_difference",
    "sevenstep_center_minus_outer_low_clock", "sevenstep_adjacent_reset_signed_deadline_difference",
    "LR_first_join_at20_mask", "deadline_12k_arm_stages_base3",
    "fourstep_deadline_12k_arm_stages_base3", "sevenstep_deadline_12k_arm_stages_base3"
};
struct Count {
    U flags[8]{};
    std::array<Bucket, MetricCount> hist;
};

void record(Count& counts, U v, int k, int dl, int dc, int dr,
            int left_meeting, int right_meeting, int outer_meeting) {
    const int deadline = 12 * k;
    const auto left = land(2*v, k*k);
    const auto center = land(2*v+1, k*k);
    const auto right = land(2*v+2, k*k);
    const auto put = [&](Metric metric, int value) { counts.hist[metric].add(value); };
    put(DeadlineDifference, left_meeting-right_meeting);
    put(LaterExcess, std::max(left_meeting, right_meeting)-deadline);
    put(OuterMeeting, outer_meeting);
    put(CenterLow, center.at);
    put(LeftLow, left.at);
    put(RightLow, right.at);
    put(CenterMinusBoth, center.at-std::max(left.at, right.at));
    put(BeforeTwoMask, (dl+1<=6*k) + 2*(dc+1<=6*k) + 4*(dr+1<=6*k));

    if (k >= 38) {
        const bool four = v%8 == 4, seven = v%64 == 44;
        const int absent = -20000;
        if (four && (left.at!=right.at || left.value!=right.value))
            throw std::runtime_error("four-step outer landing mismatch");
        put(FourStepArrival, four ? center.at-left.at : absent);
        put(FourStepTail, four ? (dc-center.at)-(dl-left.at) : absent);
        put(FourStepDeadline, four ? left_meeting-right_meeting : absent);
        put(SevenStepArrival, seven ? center.at-left.at : absent);
        put(SevenStepDeadline, seven ? left_meeting-right_meeting : absent);
        const W left_site = advance(dl>=dc ? 2*v : 2*v+1, left_meeting);
        const W right_site = advance(dc>=dr ? 2*v+1 : 2*v+2, right_meeting);
        put(Fork20, (left_site==20) + 2*(right_site==20));
        if (k == 39) {
            const auto stage = [deadline](Land low, int depth) {
                if (depth <= deadline) return 0;
                return low.at <= deadline ? 1 : 2;
            };
            const int code = stage(left,dl) + 3*stage(center,dc) + 9*stage(right,dr);
            put(Stage, code);
            put(FourStepStage, four ? code : absent);
            put(SevenStepStage, seven ? code : absent);
        }
    }
}
void process(int k,int shard,const std::string &dir,Prefix &p) {
    const U start=U(1)<<(k-1), width=U(1)<<std::min(k-1,SHARD), lo=start+shard*width,hi=lo+width;
    std::string path=dir+"/k"+std::to_string(k)+"-"+std::to_string(shard)+".csv";
    if(std::filesystem::exists(path))return;
    Count c;
    std::vector<U> stamp(p.row.size(),0);
    int H=12*k;
    for(U base=lo;base<hi;base+=p.row.size()) {
        U q=base>>p.s;
        for(auto &u:p.sites) {
            u.x=u.a*q+u.b;
            // All three seeds here are >=2^(k-1), so in their first s<=k-3
            // steps they stay >=4. Their first-2 depths therefore add exactly.
            u.d=p.s+depth(u.x);
        }
        for(const auto &u:p.sites) {
            if(u.d< H)continue;
            for(unsigned off:u.owners) {
                if(stamp[off]==base)continue;
                stamp[off]=base;
                auto ids=p.row[off];
                const auto &a=p.sites[ids[0]],&b=p.sites[ids[1]],&d=p.sites[ids[2]];
                U v=base+off;
                bool L=(a.x!=b.x) && !met(2*v,2*v+1,1+a.d,1+b.d,H);
                bool R=(b.x!=d.x) && !met(2*v+1,2*v+2,1+b.d,1+d.d,H);
                bool C=(a.x!=d.x) && !met(v,v+1,a.d,d.d,H-1);
                unsigned mask=4*L+2*R+C;
                if(mask)c.flags[mask]++;
                if(L&&R) {
                    int ml=first(2*v,2*v+1,1+a.d,1+b.d,H+1);
                    int mr=first(2*v+1,2*v+2,1+b.d,1+d.d,H+1);
                    int mo;
                    if(a.x==d.x) {
                        int lo_m=0,hi_m=p.s+1;
                        while(lo_m<hi_m){int mid=(lo_m+hi_m)/2;
                            if(met(2*v,2*v+2,1+a.d,1+d.d,mid))hi_m=mid;else lo_m=mid+1;}
                        mo=lo_m;
                    } else mo=first(2*v,2*v+2,1+a.d,1+d.d,0);
                    record(c,v,k,1+a.d,1+b.d,1+d.d,ml,mr,mo);
                }
            }
        }
    }
    c.flags[0]=width;
    for(int i=1;i<8;++i)c.flags[0]-=c.flags[i];
    if (c.flags[0] > width) throw std::runtime_error("too many flagged parents");
    std::ofstream f(path+".part");
    f<<"meta,"<<k<<","<<shard<<","<<lo<<","<<hi<<"\n";
    for(int i=0;i<8;i++)f<<"flags,"<<i<<","<<c.flags[i]<<"\n";
    std::vector<unsigned> indices(c.hist.size());for(unsigned i=0;i<indices.size();++i)indices[i]=i;
    std::sort(indices.begin(),indices.end(),[](unsigned a,unsigned b){return std::string(names[a])<names[b];});
    for(auto i:indices){const auto &z=c.hist[i];for(int n=z.low;n<=z.high;++n)if(z.bins[MAXH+n])f<<names[i]<<","<<n<<","<<z.bins[MAXH+n]<<"\n";}
    f.close();if(!f)throw std::runtime_error("receipt write");
    std::filesystem::rename(path+".part",path);
}
int main(int argc,char**argv) {
#ifdef __APPLE__
    if(pthread_set_qos_class_self_np(QOS_CLASS_UTILITY,0))throw std::runtime_error("QoS");
#endif
    if(argc!=5)throw std::runtime_error("rank first_shard past_shard directory");
    int k=std::stoi(argv[1]),i=std::stoi(argv[2]),last=std::stoi(argv[3]);
    if(k<8||k>39||i<0||last>(1<<std::max(k-1-SHARD,0))||last<=i)throw std::runtime_error("bounds");
    init();Prefix p(k);
    for(;i<last;++i)process(k,i,argv[4],p);
}
