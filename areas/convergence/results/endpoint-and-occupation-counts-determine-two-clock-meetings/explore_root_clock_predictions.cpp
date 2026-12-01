// Reuse the reviewed scanner's closed-cycle cache and exact two-clock query.
// The earlier node ships its scanner as a single translation unit.
// The embedded CLI is never called here; its implicit return is special to main.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main power_width_scanner_main
#include "../ordinary-power-width-pairs-test-adjacent-survival/explore_ordinary_pair_misses.cpp"
#undef main
#pragma GCC diagnostic pop
#include <unordered_map>

struct Totals { U hit = 0, miss = 0; };

void diagnose(int rank, int d) {
    const U shell = U(1) << rank, width = U(1) << (rank / 2);
    const int limit = 12 * rank;
    Dynamics f(d);
    std::vector<Record> ring(width);
    std::vector<std::deque<U>> slow(f.period.size());
    std::unordered_map<U, Totals> clocks;
    std::array<Totals, 2> by_number{};
    std::array<Totals, 8> by_excess{};
    auto root_time = [&](const Info &v) {
        int period = f.period[v.component];
        return v.depth + (period - v.phase) % period;
    };
    auto bin = [](int excess) {
        int i = 0;
        while (i < 7 && excess >= (2 << i)) ++i;
        return i;
    };
    for (U x = shell; x < 2 * shell + width - 1; ++x) {
        Record current = f.read(x, limit);
        int component = current.info.component, tx = root_time(current.info);
        auto &recent = slow[component];
        while (!recent.empty() && recent.front() + width <= x) recent.pop_front();
        const U left = std::max(shell, x - width + 1);
        auto test = [&](U y) {
            const Record &other = ring[y % width];
            if (other.info.component != component) return;
            int ty = root_time(other.info), early = std::min(tx, ty), late = std::max(tx, ty);
            U right = std::min(y, 2 * shell - 1);
            U weight = 2 * (right - left + 1);
            bool missing = f.misses(current, other, limit);
            auto add = [&](Totals &t) { if (missing) t.miss += weight; else t.hit += weight; };
            add(by_number[early > limit]);
            add(by_excess[bin(late - limit)]);
            if (early <= limit) {
                // Exact component, two native first-root clocks, and which start is larger.
                if (late >= (1 << 16)) throw std::runtime_error("root-clock key overflow");
                U key = (((U(component) << 16 | late) << 16 | early) << 1) | (tx > limit);
                add(clocks[key]);
            }
        };
        if (tx > limit) {
            U diagonal = std::min(x, 2 * shell - 1) - left + 1;
            by_number[1].hit += diagonal;
            by_excess[bin(tx - limit)].hit += diagonal;
            for (U y = left; y < x; ++y) test(y);
            recent.push_back(x);
        } else {
            for (U y : recent) test(y);
        }
        ring[x % width] = current;
    }
    U errors = 0;
    for (const auto &entry : clocks) errors += std::min(entry.second.hit, entry.second.miss);
    std::cout << rank << ' ' << d << ' ' << shell * width * width;
    for (const auto &v : by_number) std::cout << ' ' << v.hit + v.miss << ' ' << v.miss;
    std::cout << ' ' << errors;
    for (const auto &v : by_excess) std::cout << ' ' << v.hit + v.miss << ' ' << v.miss;
    std::cout << '\n';
}

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    int rank = std::stoi(argv[1]), d = std::stoi(argv[2]);
    if (rank < 7 || rank > 30 || (d != 1 && d != 5 && d != 7 && d != 13 && d != 61)) return 2;
    diagnose(rank, d);
}
