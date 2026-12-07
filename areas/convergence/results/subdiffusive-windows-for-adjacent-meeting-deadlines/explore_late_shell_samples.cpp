// Exact shortcut trace calculations for a reproducible stratified sample of positive 3x+1.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <cmath>
#include <fstream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using Integer = __uint128_t;
constexpr int block_bits = 10;
constexpr Integer cache_size = Integer{1} << 20;
struct AffineBlock { Integer slope, intercept; };

Integer shortcut(Integer value) {
    if (value % 2 == 0) return value / 2;
    if (value > (std::numeric_limits<Integer>::max()-1)/3)
        throw std::overflow_error("odd step exceeds integer range");
    return (3*value+1)/2;
}

class Trajectories {
    std::vector<int> to_two;
    std::array<std::vector<AffineBlock>, block_bits+1> blocks;

    Integer jump(Integer value, int bits) const {
        auto [slope, intercept] = blocks[bits][value % (Integer{1} << bits)];
        Integer quotient = value >> bits;
        if (quotient > (std::numeric_limits<Integer>::max()-intercept)/slope)
            throw std::overflow_error("affine block exceeds integer range");
        return slope*quotient+intercept;
    }
public:
    Trajectories(): to_two(cache_size,-1) {
        to_two[2] = 0;
        for (Integer start=1; start<cache_size; ++start) {
            Integer value=start;
            std::vector<Integer> path;
            while (value>=cache_size || to_two[value]<0) {
                path.push_back(value);
                if (path.size()>10000) throw std::runtime_error("unchecked path in cache");
                value=shortcut(value);
            }
            int time=to_two[value];
            for (auto it=path.rbegin(); it!=path.rend(); ++it) {
                ++time;
                if (*it<cache_size) to_two[*it]=time;
            }
        }
        for (int bits=1; bits<=block_bits; ++bits) {
            for (Integer r=0; r<(Integer{1}<<bits); ++r) {
                Integer value=r, slope=1;
                for (int i=0; i<bits; ++i) {
                    if (value%2) slope*=3;
                    value=shortcut(value);
                }
                blocks[bits].push_back({slope,value});
            }
        }
    }
    Integer advance(Integer value, int steps) const {
        while (steps>=block_bits) { value=jump(value,block_bits); steps-=block_bits; }
        return steps ? jump(value,steps) : value;
    }
    int depth(Integer value) const {
        int time=0;
        while (value>=cache_size) {
            // All intermediate values are ≥value/2^block_bits, so a jump cannot skip 2.
            value=jump(value,block_bits);
            time+=block_bits;
            if (time>10000) throw std::runtime_error("unchecked path above cache");
        }
        return time+to_two[value];
    }
    bool meet(Integer deep, Integer shallow, int height, int gap, int from, int until) const {
        if (height<=until) return true;
        if (gap>until-from) return false;
        return advance(deep,until)==advance(shallow,until-gap);
    }
};

using Word = std::uint64_t;

Word mix(Word x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}

std::string decimal(Integer x) {
    std::string result;
    do { result.push_back(char('0' + x % 10)); x /= 10; } while (x);
    std::reverse(result.begin(),result.end());
    return result;
}

Integer sample(int rank, int strata_bits, Word index, Word key) {
    Word seed = mix(key ^ mix(rank) ^ index);
    Integer choice = (Integer{mix(seed)} << 64) | mix(seed ^ 0x243f6a8885a308d3ULL);
    int width_bits = rank - strata_bits;
    Integer mask = (Integer{1} << width_bits) - 1;
    return (Integer{1}<<rank) + (Integer{index}<<width_bits) + (choice & mask);
}

struct Landing { Integer value; int clock; };
Landing first_landing(Integer value, Integer threshold) {
    int time=0;
    while (value>threshold) {
        value=shortcut(value);
        if (++time>10000) throw std::runtime_error("unresolved first landing");
    }
    return {value,time};
}

int main(int argc, char **argv) {
    if (argc < 6) throw std::invalid_argument("expected strata_bits key summary_csv missed_csv ranks...");
    int strata_bits=std::stoi(argv[1]);
    Word key=std::stoull(argv[2]);
    if (strata_bits<0 || strata_bits>34) throw std::out_of_range("strata_bits");
    std::ofstream summary(argv[3]), missed(argv[4]);
    if (!summary || !missed) throw std::runtime_error("unable to open output");
    summary<<"k,strata_bits,key,total,A,E,F,full_band_floor_cuberoot,full_band_floor_sqrt,late_excess_le_floor_sqrt,excess,count\n";
    missed<<"k,n,left_to_two,right_to_two,full_deadline,suffix_deadline,R,left_landing,left_clock,right_landing,right_clock\n";
    Trajectories orbits;
    for (int rank_arg=5;rank_arg<argc;++rank_arg) {
        int k=std::stoi(argv[rank_arg]);
        if (k<strata_bits || k<4 || k>100) throw std::out_of_range("rank");
        int cube=1,sqrt_floor=1;
        while ((cube+1)*(cube+1)*(cube+1)<=k) ++cube;
        while ((sqrt_floor+1)*(sqrt_floor+1)<=k) ++sqrt_floor;
        Word total=Word{1}<<strata_bits, survivors=0,full_misses=0,suffix_misses=0;
        Word near_cube=0,near_sqrt=0,small_excess=0;
        std::map<int,Word> hist;
        for (Word index=0;index<total;++index) {
            Integer n=sample(k,strata_bits,index,key);
            int left=orbits.depth(n),right=orbits.depth(n+1);
            int height=std::max(left,right),gap=std::abs(left-right);
            Integer deep=left>=right ? n : n+1,shallow=left>=right ? n+1 : n;
            bool early=orbits.meet(deep,shallow,height,gap,0,k);
            survivors+=!early;
            if (height<12*k-sqrt_floor) continue;
            auto meet=[&](int lower,int upper){ return orbits.meet(deep,shallow,height,gap,lower,upper); };
            auto deadline=[&](int lower,int lo) {
                int hi=height;
                while (lo<hi) {
                    int mid=lo+(hi-lo)/2;
                    if (meet(lower,mid)) hi=mid; else lo=mid+1;
                }
                return lo;
            };
            if (!early) {
                if (!meet(0,12*k-sqrt_floor-1) && meet(0,12*k+sqrt_floor)) ++near_sqrt;
                if (!meet(0,12*k-cube-1) && meet(0,12*k+cube)) ++near_cube;
            }
            bool full=!meet(0,12*k),suffix=!meet(k,12*k);
            full_misses+=full;
            if (!suffix) {
                if (full) throw std::logic_error("full miss outside suffix misses");
                continue;
            }
            ++suffix_misses;
            int suffix_deadline=deadline(k,12*k+1);
            int full_deadline=deadline(0,full ? 12*k+1 : 0);
            int excess=suffix_deadline-12*k;
            small_excess+=(excess<=sqrt_floor);
            ++hist[excess];
            for (int R : {k,k*k}) {
                Landing a=first_landing(n,R),b=first_landing(n+1,R);
                missed<<k<<','<<decimal(n)<<','<<left<<','<<right<<','<<full_deadline<<','<<suffix_deadline
                      <<','<<R<<','<<decimal(a.value)<<','<<a.clock<<','<<decimal(b.value)<<','<<b.clock<<'\n';
            }
        }
        if (hist.empty()) hist[0]=0;
        for (auto [excess,number] : hist)
            summary<<k<<','<<strata_bits<<','<<key<<','<<total<<','<<survivors<<','<<full_misses
                   <<','<<suffix_misses<<','<<near_cube<<','<<near_sqrt<<','<<small_excess<<','<<excess<<','<<number<<'\n';
        summary.flush(); missed.flush();
        if (!summary || !missed) throw std::runtime_error("receipt output failed");
    }
}
