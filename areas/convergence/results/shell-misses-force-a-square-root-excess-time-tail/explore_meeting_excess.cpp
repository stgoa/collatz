// Complete-shell census for the raw positive 3x+1 shortcut. C++17, no libraries.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using Integer = std::uint64_t;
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

int main(int argc, char **argv) {
    if (argc!=3) throw std::invalid_argument("supply first and last shell");
    int first=std::stoi(argv[1]), last=std::stoi(argv[2]);
    if (first<1 || first>last || last>36) throw std::out_of_range("unsupported shells");
    Trajectories orbits;
    std::cout << "k,A,E,F,excess,count\n";
    for (int k=first; k<=last; ++k) {
        Integer size=Integer{1}<<k, survivors=0, full_misses=0, suffix_misses=0;
        std::map<int,Integer> histogram;
        int left=orbits.depth(size);
        for (Integer n=size; n<2*size; ++n) {
            int right=orbits.depth(n+1), height=std::max(left,right), gap=std::abs(left-right);
            Integer deep=left>=right ? n : n+1, shallow=left>=right ? n+1 : n;
            if (!orbits.meet(deep,shallow,height,gap,0,k)) ++survivors;
            if (height>12*k) {
                bool full=!orbits.meet(deep,shallow,height,gap,0,12*k);
                bool suffix=!orbits.meet(deep,shallow,height,gap,k,12*k);
                full_misses+=full;
                if (suffix) {
                    ++suffix_misses;
                    int lo=12*k+1, hi=height;
                    while (lo<hi) {
                        int mid=lo+(hi-lo)/2;
                        if (orbits.meet(deep,shallow,height,gap,k,mid)) hi=mid;
                        else lo=mid+1;
                    }
                    ++histogram[lo-12*k];
                } else if (full) throw std::logic_error("full miss outside suffix misses");
            }
            left=right;
        }
        if (histogram.empty()) histogram[0]=0;
        for (const auto& [excess,count]:histogram)
            std::cout<<k<<','<<survivors<<','<<full_misses<<','<<suffix_misses<<','<<excess<<','<<count<<'\n';
        std::cout<<std::flush;
        if (!std::cout) throw std::runtime_error("receipt output failure");
    }
}
