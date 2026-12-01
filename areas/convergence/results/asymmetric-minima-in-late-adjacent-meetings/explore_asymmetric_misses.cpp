// Exhaustive finite positive shortcut census. Run with explore_asymmetric_misses.py.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#ifdef __APPLE__
#include <pthread/qos.h>
#endif
#include <utility>
#include <vector>
using U = uint64_t;
using W = __uint128_t; // Guarded wide arithmetic for orbit excursions.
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
// k<=39 and shell inputs guarantee that states up to k fit in 64 bits.
U early(U x, int j) {
    while (j >= JB) {
        x = narrow_jump(x, JB);
        j -= JB;
    }
    return j ? narrow_jump(x, j) : x;
}
W advance(W x, int j) {
    while (j >= JB) {
        x = jump(x, JB);
        j -= JB;
    }
    return j ? jump(x, j) : x;
}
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
            if (x >= (1 << JB) + 2) {
                x = jump(x, JB);
                j += JB;
            } else {
                x = wide_step(x);
                ++j;
            }
            if (j > 20000)
                throw std::runtime_error("cache unresolved");
        }
        int t = j + cache[U(x)];
        if (t > 65535)
            throw std::overflow_error("cache depth");
        cache[n] = t;
    }
}
struct Site {
    U slope, offset, at_s, at_k;
    int d;
};
struct Prefix {
    int s;
    std::vector<Site> sites;
    std::vector<unsigned> ids;
    struct Edge {
        unsigned first, second, n;
    };
    std::vector<Edge> links;
    std::vector<std::vector<unsigned>> owners;
    explicit Prefix(int k) : s(std::min(20, k - 2)) {
        std::map<std::pair<U, U>, unsigned> index;
        for (U p = 0; p <= (U(1) << s); ++p) {
            U a = 1, b = p;
            for (int j = 0; j < s; ++j) {
                if (b & 1)
                    a *= 3;
                b = step(b);
            }
            auto at = index.emplace(std::make_pair(a, b), sites.size());
            if (at.second)
                sites.push_back({a, b, 0, 0, 0});
            ids.push_back(at.first->second);
        }
        owners.resize(sites.size());
        std::map<std::pair<unsigned, unsigned>, unsigned> mult;
        for (unsigned p = 0; p < ids.size(); ++p) {
            owners[ids[p]].push_back(p);
            if (p && ids[p - 1] != ids[p])
                ++mult[std::minmax(ids[p - 1], ids[p])];
        }
        for (auto [edges, count] : mult)
            links.push_back({edges.first, edges.second, count});
    }
    void fill(U q, int k) {
        for (auto &x : sites) {
            x.at_s = x.slope * q + x.offset;
            x.at_k = early(x.at_s, k - s);
            // A visit to 2 at clock j<=k forces 2>=2^(k-j)*3^odd, hence no odd input.
            // Only the lower shell endpoint sees 2 before k: it is 1 at k and first saw 2 at k-1.
            x.d = x.at_k == 1 ? k - 1 : k + depth(x.at_k);
        }
    }
};
bool meeting_in_window(U n, U m, int height, int gap, int start, int end) {
    if (height <= end)
        return true;
    if (gap > end - start)
        return false;
    return advance(n, end) == advance(m, end - gap);
}
struct Stat {
    std::map<std::string, std::map<U, U>> h;
    U A = 0, E = 0, F = 0;
    void add(const std::string &s, U v) { ++h[s][v]; }
};
U minimum(U n, int t) {
    W x = n;
    U lo = n;
    for (int i = 1; i <= t && lo > 1; ++i) {
        x = wide_step(x);
        if (x < lo)
            lo = U(x);
    }
    return lo;
}
int bit_length(U x) { return 64 - __builtin_clzll(x); }
void record(Stat &s, U n, int k, int h, int g, bool left_deep) {
    U deep = left_deep ? n : n + 1, shallow = left_deep ? n + 1 : n;
    int lo = 12 * k + 1, hi = h;
    while (lo < hi) {
        int m = (lo + hi) / 2;
        if (meeting_in_window(deep, shallow, h, g, 0, m))
            hi = m;
        else
            lo = m + 1;
    }
    U minimum0 = minimum(n, 6 * k), minimum1 = minimum(n + 1, 6 * k);
    U a = std::min(minimum0, minimum1), b = std::max(minimum0, minimum1);
    s.add("excess", lo - 12 * k);
    s.add("saving8", h - 2 - lo);
    s.add("two_minimum_bitlengths_sorted", 128 * bit_length(a) + bit_length(b));
    s.add("number_reaching_1_by_6k", (a == 1) + (b == 1));
    s.add("number_reaching_k_squared_by_6k", (a <= U(k * k)) + (b <= U(k * k)));
    s.add("smaller_minimum_bits_left_right_tie", minimum0 < minimum1   ? 0
                                                 : minimum0 > minimum1 ? 1
                                                                       : 2);
    s.add("both_rescue_flags_18k_24k", (lo <= 18 * k) + 2 * (lo <= 24 * k));
    s.add("fast_at_1_and_slow_above_k_squared", a == 1 && b > U(k * k));
}
void scan(int k, int chunk, const std::string &dir, Prefix &p) {
    U size = U(1) << k, gran = U(1) << std::min(k, SHARD), u0 = size + chunk * gran,
      last = u0 + gran;
    std::string out = dir + "/k" + std::to_string(k) + "-" + std::to_string(chunk) + ".csv";
    if (std::filesystem::exists(out))
        return;
    Stat stat;
    auto begin = std::chrono::steady_clock::now();
    U mask = (U(1) << p.s) - 1;
    for (U base = u0; base < last; base += mask + 1) {
        p.fill(base >> p.s, k);
        for (const auto &e : p.links)
            if (p.sites[e.first].at_k != p.sites[e.second].at_k)
                stat.A += e.n;
        for (unsigned idx = 0; idx < p.sites.size(); ++idx) {
            const auto &l = p.sites[idx];
            if (l.d <= 12 * k)
                continue;
            // Only a site with sufficient depth can be the deeper member of a miss.
            for (unsigned off : p.owners[idx]) {
                for (int side : {0, 1}) {
                    if ((side == 0 && off == mask + 1) || (side == 1 && !off))
                        continue;
                    const auto &r = p.sites[p.ids[side == 0 ? off + 1 : off - 1]];
                    if (l.d < r.d || (l.d == r.d && side == 1))
                        continue;
                    const U n = base + off - side, deep = base + off,
                            shallow = side == 0 ? n + 1 : n;
                    const int gap = l.d - r.d;
                    bool f = !meeting_in_window(deep, shallow, l.d, gap, k, 12 * k);
                    bool e = !meeting_in_window(deep, shallow, l.d, gap, 0, 12 * k);
                    stat.E += e;
                    stat.F += f;
                    if (e) {
                        if (!f || l.at_k == r.at_k)
                            throw std::runtime_error("non-nested traces");
                        record(stat, n, k, l.d, gap, side == 0);
                    }
                }
            }
        }
    }
    std::string tmp = out + ".partial";
    std::ofstream f(tmp);
    f << "meta," << k << ',' << chunk << ',' << u0 << ',' << last << ',' << stat.A << ',' << stat.E
      << ',' << stat.F << '\n';
    for (const auto &[s, v] : stat.h) {
        for (const auto &[val, count] : v)
            f << s << ',' << val << ',' << count << '\n';
    }
    f.close();
    if (!f)
        throw std::runtime_error("checkpoint write");
    std::filesystem::rename(tmp, out);
    std::cerr << "rank " << k << " shard " << chunk << " full misses " << stat.E << " seconds "
              << std::chrono::duration<double>(std::chrono::steady_clock::now() - begin).count()
              << std::endl;
}
int main(int argc, char **argv) {
#ifdef __APPLE__
    if (pthread_set_qos_class_self_np(QOS_CLASS_UTILITY, 0) != 0)
        throw std::runtime_error("unable to request utility thread QoS");
#endif
    if (argc != 6)
        throw std::runtime_error("rank first_shard past_last stride dir");
    int k = std::stoi(argv[1]), start = std::stoi(argv[2]), stop = std::stoi(argv[3]),
        stride = std::stoi(argv[4]);
    if (k < 8 || k > 39 || start < 0 || stop > (1 << std::max(0, k - SHARD)) || stride < 1)
        throw std::runtime_error("input range");
    init();
    Prefix p(k);
    for (int chunk = start; chunk < stop; chunk += stride)
        scan(k, chunk, argv[5], p);
}
