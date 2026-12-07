// Complete independent-clock chart scan. Every orbit must close within the guards.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using Site = std::uint64_t;
constexpr int infinity = std::numeric_limits<int>::max();

struct Path {
    static constexpr int slots = 16384;
    std::array<Site, slots> keys{};
    std::array<int, slots> epochs{}, clocks{};
    int epoch = 0;
    std::vector<Site> sites;
    Site cycle_minimum = 0;
    Site minimum = 0;
    int minimum_clock = 0;

    int lookup(Site site) const {
        Site hash = site;
        hash ^= hash >> 30;
        hash *= 0xbf58476d1ce4e5b9ULL;
        hash ^= hash >> 27;
        int i = static_cast<int>(hash & (slots - 1));
        while (epochs[i] == epoch && keys[i] != site) i = (i + 1) & (slots - 1);
        return i;
    }

    void trace(Site site, int d) {
        ++epoch; // At most 2^(32-7) starts for any supported rank.
        sites.clear();
        minimum = site;
        minimum_clock = 0;
        for (int t = 0; t < slots / 2; ++t) {
            int i = lookup(site);
            if (epochs[i] == epoch) {
                cycle_minimum = *std::min_element(sites.begin() + clocks[i], sites.end());
                return;
            }
            epochs[i] = epoch;
            keys[i] = site;
            clocks[i] = t;
            sites.push_back(site);
            if (site < minimum) {
                minimum = site;
                minimum_clock = t;
            }
            if (site % 2) {
                if (site > (std::numeric_limits<Site>::max() - d) / 3)
                    throw std::overflow_error("odd shortcut step exceeds uint64");
                site = (3 * site + d) / 2;
            } else {
                site /= 2;
            }
        }
        throw std::runtime_error("orbit closure not established");
    }

    int meet(const Path &other) const {
        if (cycle_minimum != other.cycle_minimum) return infinity;
        int best = infinity;
        for (int t = 0; t < static_cast<int>(sites.size()) && t < best; ++t) {
            int i = other.lookup(sites[t]);
            if (other.epochs[i] == other.epoch) best = std::min(best, std::max(t, other.clocks[i]));
        }
        if (best == infinity) throw std::logic_error("shared cycle had no common state");
        return best;
    }

    int first_landing(Site cutoff) const {
        for (int t = 0; t < static_cast<int>(sites.size()); ++t)
            if (sites[t] <= cutoff) return t;
        return infinity;
    }
};

struct Edge { int meeting_clock, category; };

Edge classify(const Path &left, const Path &right, int rank, Site cutoff) {
    int meeting = left.meet(right);
    if (meeting == infinity) return {meeting, 1}; // distinct cycles
    if (meeting <= 12 * rank) return {meeting, 0};
    int left_entry = left.first_landing(cutoff), right_entry = right.first_landing(cutoff);
    if (std::max(left_entry, right_entry) > 6 * rank) return {meeting, 2};
    if (left.minimum_clock - left_entry > 2 * rank || right.minimum_clock - right_entry > 2 * rank)
        return {meeting, 3};
    if (left.minimum == right.minimum) throw std::logic_error("common minimum contradicts late meeting");
    return {meeting, 4}; // distinct forward minima reached on time in the same component
}

void census(int rank, int d) {
    Site cutoff = Site(rank) * rank * rank * rank;
    std::array<Path, 3> paths;
    std::array<Site, 25> counts{}, first{};
    Site total = 0, early = 0, late = 0;
    for (Site w = (Site(1) << rank) + 88; w < (Site(1) << (rank + 1)); w += 128) {
        ++total;
        for (int arm = 0; arm < 3; ++arm) paths[arm].trace(w + arm, d);
        Edge left = classify(paths[0], paths[1], rank, cutoff);
        Edge right = classify(paths[1], paths[2], rank, cutoff);
        int first_edge_meeting = std::min(left.meeting_clock, right.meeting_clock);
        if (first_edge_meeting > rank) ++early;
        if (first_edge_meeting <= 12 * rank) continue;
        ++late;
        int index = 5 * left.category + right.category;
        if (counts[index]++ == 0) first[index] = w;
    }
    std::cout << rank << ' ' << d << ' ' << total << ' ' << early << ' ' << late;
    for (int i = 0; i < 25; ++i)
        if (counts[i]) std::cout << ' ' << i << '/' << counts[i] << '/' << first[i];
    std::cout << '\n';
}

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    int rank = std::stoi(argv[1]), d = std::stoi(argv[2]);
    if (rank < 7 || rank > 32 || (d != 1 && d != 5 && d != 7 && d != 13 && d != 61)) return 2;
    census(rank, d);
}
