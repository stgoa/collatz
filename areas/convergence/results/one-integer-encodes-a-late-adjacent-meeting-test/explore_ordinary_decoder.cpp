// Optional C++17 kernel. The Python driver builds the JSON and checks literal paths.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using u64 = std::uint64_t;
using u128 = __uint128_t;  // GCC/Clang extension, checked before every 3x+1.
using small = std::uint16_t;
constexpr unsigned flag = 1U << 15;
constexpr unsigned mask = flag - 1;
constexpr unsigned guard = 100000;
constexpr u128 max128 = ~static_cast<u128>(0);

std::string decimal(u128 value) {
    std::string s;
    do { s.push_back(static_cast<char>('0' + value % 10)); value /= 10; } while (value);
    std::reverse(s.begin(), s.end());
    return s;
}

u128 step(u128 x) {
    if ((x & 1) == 0) return x >> 1;
    if (x > (max128 - 1) / 3) throw std::overflow_error("shortcut exceeds 128 bits");
    return (3*x + 1) >> 1;
}

unsigned bits(unsigned n) {
    unsigned b = 0;
    do { ++b; n >>= 1; } while (n);
    return b;
}

unsigned gap_mod(unsigned j) {
    unsigned b = bits(j);
    return 1U << (bits(std::max(1U, 4*j / (b * bits(b)))) - 1);
}

unsigned cutoff(unsigned j) {
    unsigned b = bits(j);
    return std::max(12*j, j*j / (b*b*b*b));
}

struct Record { unsigned depth; bool five; };

class DepthTable {
    std::vector<small> data;
    static constexpr unsigned jump_bits = 12;
    static constexpr unsigned period = 1U << jump_bits;
    struct Jump { unsigned factor, tail; };
    Jump jumps[period];
public:
    explicit DepthTable(unsigned logsize) : data(1U << logsize, 0) {
        for (unsigned r=0; r<period; ++r) {
            unsigned x=r, factor=1;
            for (unsigned i=0; i<jump_bits; ++i) {
                if (x & 1) { factor *= 3; x=(3*x+1)/2; } else { x/=2; }
            }
            jumps[r] = {factor, x};
        }
        data[2] = 1;  // one plus the depth prevents an uninitialized zero being read.
        std::vector<u128> path;
        for (std::size_t v = 1; v < data.size(); ++v) {
            if (data[v]) continue;
            path.clear();
            u128 x = v;
            while (x >= data.size() || data[static_cast<std::size_t>(x)] == 0) {
                if (path.size() >= guard) throw std::runtime_error("uncertified table path");
                path.push_back(x);
                x = step(x);
            }
            unsigned rec = data[static_cast<std::size_t>(x)];
            while (!path.empty()) {
                x = path.back();
                path.pop_back();
                if ((rec & mask) >= mask) throw std::runtime_error("depth packing overflow");
                rec += 1;
                if (x == 5) rec |= flag;
                if (x < data.size()) data[static_cast<std::size_t>(x)] = static_cast<small>(rec);
            }
        }
    }
    Record lookup(u128 x) const {
        unsigned n = 0;
        while (x >= data.size()) {
            if (n > guard) throw std::runtime_error("uncertified seed path");
            // The minimum in a full jump exceeds 5. The upper check also
            // protects every internal step since (3/2)^12 < 256.
            if (x > 5U*period && x < (max128 >> 8)) {
                auto jump = jumps[static_cast<unsigned>(x) & (period-1)];
                x = (x >> jump_bits) * jump.factor + jump.tail;
                n += jump_bits;
            } else { x=step(x); ++n; }
        }
        unsigned rec = data[static_cast<std::size_t>(x)];
        if (!rec) throw std::runtime_error("uninitialized table entry");
        return {n + (rec & mask) - 1, (rec & flag) != 0};
    }
};

struct Visit { u128 value; unsigned time; };

Visit first_low(u128 x, unsigned threshold) {
    unsigned t = 0;
    while (x > threshold) { x = step(x); ++t; }
    return {x, t};
}

struct Contact { u128 value; unsigned a, b; };
Contact first_contact(u128 x, u128 y, unsigned a, unsigned b) {
    unsigned i=0, l=0;
    while (a-i > b-l) { x=step(x); ++i; }
    while (b-l > a-i) { y=step(y); ++l; }
    while (x != y) {
        if (i >= a || l >= b) throw std::runtime_error("depth-to-2 alignment failed");
        x=step(x); y=step(y); ++i; ++l;
    }
    return {x, i, l};
}

u64 mix(u64 x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

u128 seed(unsigned j, unsigned b, u64 i) {
    unsigned w=j-b;
    u64 key = (static_cast<u64>(j) << 48) ^ i ^ 0xd17c6a24b903ef58ULL;
    u128 noise = (static_cast<u128>(mix(key))<<64) | mix(key ^ 0x68e31da4eedd8277ULL);
    const u128 one = 1;
    return (one<<j) + (static_cast<u128>(i)<<w) + (noise & ((one<<w)-1));
}

void hist_add(std::vector<u64> &h, unsigned index) {
    if (index >= h.size()) h.resize(index+1);
    ++h[index];
}

void histogram(const std::string &tag, const std::vector<u64> &values) {
    std::cout << tag;
    for (unsigned i=0; i<values.size(); ++i)
        if (values[i]) std::cout << ' ' << i << '=' << values[i];
    std::cout << '\n';
}

void run(const DepthTable &depth, unsigned j, unsigned b) {
    if (j < 4 || j>100 || b>j || b>32) throw std::runtime_error("unsupported run");
    const unsigned q=gap_mod(j), deadline=cutoff(j);
    std::vector<u128> powers(q, 1);
    for (unsigned i=1; i<q; ++i) powers[i]=3*powers[i-1];
    u64 missed=0, xor_all=0, xor_miss=0, same_low=0, immediate=0, depth_exceeded=0;
    std::vector<u64> gaps, gap_xor, tested_gap, low_class(4), root_class(4), hit_upper, hit_lower, excess, low_pair;
    std::cout << "run " << j << ' ' << b << ' ' << q << ' ' << deadline << '\n';
    for (u64 i=0; i<(1ULL<<b); ++i) {
        u128 u=(j==b) ? (static_cast<u128>(1)<<j) + i : seed(j,b,i);
        unsigned g=static_cast<unsigned>(u & (q-1));
        u128 y=(j<63) ? (static_cast<u64>(u)-1)/static_cast<u64>(powers[g])+1 : (u-1)/powers[g]+1;
        hist_add(tested_gap,g);
        if (u == y) { ++immediate; continue; }
        Record a=depth.lookup(u), l=depth.lookup(y);
        bool opposite=a.five != l.five;
        xor_all += opposite;
        if (std::max(a.depth,l.depth)<=deadline) continue;
        ++depth_exceeded;
        Contact c=first_contact(u,y,a.depth,l.depth);
        unsigned m=std::max(c.a,c.b);
        if (m<=deadline) continue;
        ++missed;
        xor_miss += opposite;
        Visit v=first_low(u,j), z=first_low(y,j);
        unsigned low=(v.time>deadline ? 1U:0U)+(z.time>deadline ? 2U:0U);
        unsigned root=(a.depth>deadline ? 1U:0U)+(l.depth>deadline ? 2U:0U);
        hist_add(gaps,g);
        if (opposite) hist_add(gap_xor,g);
        ++root_class[root]; ++low_class[low];
        if (!low && v.value==z.value) throw std::runtime_error("on-time equal landing at a miss");
        hist_add(low_pair,static_cast<unsigned>(v.value)*(j+1)+static_cast<unsigned>(z.value));
        same_low += v.value==z.value;
        hist_add(hit_upper,v.time); hist_add(hit_lower,z.time); hist_add(excess,m-deadline);
        if (low_class[low]==1) {
            std::cout<<"example "<<low<<' '<<decimal(u)<<' '<<decimal(y)<<' '<<g
                     <<' '<<decimal(v.value)<<' '<<v.time<<' '<<decimal(z.value)<<' '<<z.time
                     <<' '<<decimal(c.value)<<' '<<c.a<<' '<<c.b<<' '<<a.depth<<' '<<l.depth
                     <<' '<<a.five<<' '<<l.five<<'\n';
        }
    }
    std::cout<<"counts "<<missed<<' '<<xor_all<<' '<<xor_miss<<' '<<same_low<<' '<<immediate<<' '<<depth_exceeded<<'\n';
    histogram("tested_gap",tested_gap); histogram("miss_gap",gaps); histogram("miss_gap_xor",gap_xor);
    histogram("low_by_deadline",low_class); histogram("root_by_deadline",root_class);
    histogram("low_clock_upper",hit_upper); histogram("low_clock_lower",hit_lower);
    histogram("low_pair",low_pair);
    histogram("excess",excess);
    std::cout<<"end\n"<<std::flush;
}

int main(int argc, char** argv) {
    try {
        if (argc < 3) throw std::runtime_error("usage: kernel table_bits j:draw_bits ...");
        unsigned p=std::stoul(argv[1]);
        if (p<3 || p>27) throw std::runtime_error("unsupported table size");
        DepthTable depth(p);
        for (int i=2; i<argc; ++i) {
            std::string arg=argv[i]; auto colon=arg.find(':');
            if (colon==std::string::npos) throw std::runtime_error("bad run definition");
            run(depth,std::stoul(arg.substr(0,colon)),std::stoul(arg.substr(colon+1)));
        }
    } catch (const std::exception& e) { std::cerr<<e.what()<<'\n'; return EXIT_FAILURE; }
}
