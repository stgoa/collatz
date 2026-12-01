// Find the least terminal residue count in every translate of an affine block.
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <set>
#include <vector>

using Integer = std::int64_t;

Integer shortcut(Integer x) {
    return x % 2 ? (3*x + 1)/2 : x/2;
}

int main(int argc, char** argv) {
    if (argc != 4) return 1;
    const int bits = std::stoi(argv[1]), extra = std::stoi(argv[2]), rank = std::stoi(argv[3]);
    if (bits < 1 || extra < 1 || bits + extra > 24 || rank < bits || rank > 256) return 1;
    const unsigned modulus = 1u << (bits + extra), length = 1u << bits, mask = modulus - 1;
    std::set<unsigned> slopes;
    unsigned slope = 1;
    for (int i = 0; i <= rank - bits; ++i) {
        if (!slopes.insert(slope).second) break;
        slope = 3*slope & mask;
    }
    int height;
    Integer offset;
    while (std::cin >> height >> offset) {
        if (height < 0 || height > 24 || offset < -1000000 || offset > 1000000) return 1;
        Integer multiplier = 1;
        for (int i = 0; i < height; ++i) multiplier *= 3;
        __int128 envelope = static_cast<__int128>(multiplier)*modulus + std::abs(offset);
        for (int i = 0; i < bits + extra; ++i) envelope = (3*envelope + 3)/2;
        if (envelope > std::numeric_limits<Integer>::max()/3) return 1;
        std::vector<unsigned char> eligible(modulus);
        unsigned total = 0;
        for (unsigned residue = 0; residue < modulus; ++residue) {
            Integer x = residue, y = multiplier*residue + offset;
            int gap = height;
            for (int i = 1; i <= bits + extra; ++i) {
                gap += int(y % 2 != 0) - int(x % 2 != 0);
                x = shortcut(x);
                y = shortcut(y);
                if (gap == 0 && x == y) {
                    if (i > bits) {
                        eligible[residue] = 1;
                        ++total;
                    }
                    break;
                }
            }
        }
        unsigned minimum = static_cast<unsigned>(std::uint64_t(total)*length/modulus);
        for (unsigned s : slopes) {
            if (!minimum) break;
            unsigned sum = 0, outgoing = 0, incoming = 0;
            for (unsigned i = 0; i < length; ++i) {
                sum += eligible[incoming];
                incoming = (incoming + s) & mask;
            }
            minimum = std::min(minimum, sum);
            for (unsigned i = 1; i < modulus && minimum; ++i) {
                sum += eligible[incoming];
                sum -= eligible[outgoing];
                incoming = (incoming + s) & mask;
                outgoing = (outgoing + s) & mask;
                minimum = std::min(minimum, sum);
            }
        }
        std::cout << height << " " << offset << " " << minimum << "\n";
    }
}
