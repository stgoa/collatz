// Count full [0,12k]^2 failures for two independent offsets, with exact anchor weights.
#include <algorithm>
#include <array>
#include <cstdint>
#include <deque>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
using U = std::uint64_t;
using W = unsigned __int128;
constexpr int bits = 9;
constexpr U cap = 1 << 18;
struct Info { int component = -1, phase = 0, depth = 0; };
struct Record { U seed = 0, end = 0; Info info; };
struct Affine { U multiplier, intercept; };

class Dynamics {
    int d;
    std::array<std::vector<Affine>, bits + 1> maps;
    std::vector<Info> cache = std::vector<Info>(cap + 1);
    U max_cycle = 0;
    U step(U x) const {
        if (!(x % 2)) return x / 2;
        if (x > (std::numeric_limits<U>::max() - d) / 3) throw std::overflow_error("odd step");
        return (3 * x + d) / 2;
    }
    U jump(U x, int b) const {
        const auto f = maps[b][x & ((U(1) << b) - 1)];
        W result = W(x >> b) * f.multiplier + f.intercept;
        if (result > std::numeric_limits<U>::max()) throw std::overflow_error("affine jump");
        return U(result);
    }
    void resolve(U seed) {
        if (cache[seed].component >= 0) return;
        std::vector<U> path;
        U x = seed;
        while (x > cap || cache[x].component < 0) {
            auto visit = std::find(path.begin(), path.end(), x);
            if (visit != path.end()) {
                auto root = std::min_element(visit, path.end());
                int length = static_cast<int>(path.end() - visit);
                int component = static_cast<int>(period.size());
                period.push_back(length);
                for (auto it = visit; it != path.end(); ++it) {
                    if (*it > cap) throw std::runtime_error("cycle exceeds low cache");
                    max_cycle = std::max(max_cycle, *it);
                    int phase = (static_cast<int>(it - root) + length) % length;
                    cache[*it] = {component, phase, 0};
                }
                path.erase(visit, path.end());
                break;
            }
            if (path.size() >= 8192) throw std::runtime_error("low orbit unclosed");
            path.push_back(x);
            x = step(x);
        }
        Info info = cache[x];
        for (auto it = path.rbegin(); it != path.rend(); ++it) {
            ++info.depth;
            if (*it <= cap) cache[*it] = info;
        }
    }
public:
    std::vector<int> period;
    explicit Dynamics(int addend) : d(addend) {
        for (int b = 1; b <= bits; ++b) {
            for (U r = 0; r < (U(1) << b); ++r) {
                U x = r, multiplier = 1;
                for (int i = 0; i < b; ++i) {
                    if (x % 2) multiplier *= 3;
                    x = step(x);
                }
                maps[b].push_back({multiplier, x});
            }
        }
        for (U x = 1; x <= cap; ++x) resolve(x);
    }
    U advance(U x, int t) const {
        while (t >= bits) { x = jump(x, bits); t -= bits; }
        return t ? jump(x, t) : x;
    }
    Record read(U seed, int deadline) const {
        U x = seed;
        int time = 0;
        while (x > cap) {
            if (time > 8192) throw std::runtime_error("no certified low entrance");
            if (x > (max_cycle << bits)) { x = jump(x, bits); time += bits; }
            else { x = step(x); ++time; }
        }
        Info info = cache[x];
        info.depth += time;
        return {seed, info.depth > deadline ? advance(seed, deadline) : 0, info};
    }
    bool slow(const Info &i, int deadline) const {
        return i.depth + (period[i.component] - i.phase) % period[i.component] > deadline;
    }
    bool misses(const Record &a, const Record &b, int deadline) const {
        const Record &deeper = a.info.depth >= b.info.depth ? a : b;
        const Record &other = a.info.depth >= b.info.depth ? b : a;
        if (deeper.info.depth > deadline) {
            int residual = deadline - (deeper.info.depth - other.info.depth);
            return residual < 0 || deeper.end != advance(other.seed, residual);
        }
        int p = period[a.info.component];
        int ab = (b.info.phase - a.info.phase + p) % p;
        int ba = (p - ab) % p;
        return ab > deadline - a.info.depth && ba > deadline - b.info.depth;
    }
};

void census(int rank, int d) {
    const U shell = U(1) << rank, width = U(1) << (rank / 2);
    const int deadline = 12 * rank;
    Dynamics dynamics(d);
    std::vector<Record> ring(width);
    std::vector<U> component_counts(dynamics.period.size());
    std::vector<std::deque<U>> recent_slow(dynamics.period.size());
    U squares = 0, different = 0, same = 0, slow_sites = 0, slow_pairs = 0;
    for (U x = shell; x < 2 * shell + width - 1; ++x) {
        Record current = dynamics.read(x, deadline);
        int component = current.info.component;
        auto &bucket = recent_slow[component];
        while (!bucket.empty() && bucket.front() + width <= x) bucket.pop_front();
        auto test = [&](U y) {
            const Record &old = ring[y % width];
            if (old.info.component != component) return;
            ++slow_pairs;
            if (!dynamics.misses(current, old, deadline)) return;
            U first = std::max(shell, x - width + 1);
            U last = std::min(y, 2 * shell - 1);
            same += 2 * (last - first + 1);
        };
        if (dynamics.slow(current.info, deadline)) {
            ++slow_sites;
            for (U y = std::max(shell, x - width + 1); y < x; ++y) test(y);
            bucket.push_back(x);
        } else {
            for (U y : bucket) test(y);
        }
        auto &slot = ring[x % width];
        if (x >= shell + width) {
            auto &count = component_counts[slot.info.component];
            squares -= 2 * count - 1;
            --count;
        }
        slot = current;
        squares += 2 * component_counts[component] + 1;
        ++component_counts[component];
        if (x >= shell + width - 1) different += width * width - squares;
    }
    std::cout << rank << ' ' << d << ' ' << width << ' ' << shell * width * width
              << ' ' << different << ' ' << same << ' ' << different + same
              << ' ' << slow_sites << ' ' << slow_pairs << '\n';
}

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    int rank = std::stoi(argv[1]), d = std::stoi(argv[2]);
    if (rank < 2 || rank > 30 || (d != 1 && d != 5 && d != 7 && d != 13 && d != 61)) return 2;
    census(rank, d);
}
