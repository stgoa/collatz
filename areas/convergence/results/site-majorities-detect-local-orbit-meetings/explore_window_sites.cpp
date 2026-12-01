// Sweep exact windows of truncated shortcut paths and count visits to their most frequent site.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <unordered_map>
#include <vector>

using Site = std::uint64_t;

Site step(Site x, int d) {
    if (x % 2 == 0) return x / 2;
    if (x > (std::numeric_limits<Site>::max() - d) / 3)
        throw std::overflow_error("odd shortcut exceeds 64 bits");
    return (3 * x + d) / 2;
}

void collect_sites(std::vector<Site>& sites, Site x, int d, int deadline) {
    sites.clear();
    for (int i = 0; i <= deadline; ++i) {
        sites.push_back(x);
        // For a positive-map start >2, the first 1 follows 2. The rest adds no sites.
        // Repetition before this first 1 would have prevented the visit to 1.
        if (d == 1 && x == 1) return;
        if (i < deadline) x = step(x, d);
    }
    std::sort(sites.begin(), sites.end());
    sites.erase(std::unique(sites.begin(), sites.end()), sites.end());
}

class Window {
    std::vector<int> low = std::vector<int>(1 << 20);
    std::unordered_map<Site, int> high;
    std::vector<int> frequencies;

public:
    int maximum = 0;
    explicit Window(int width) : frequencies(width + 1) {}

    int count_at(Site v) const {
        if (v < low.size()) return low[v];
        auto it = high.find(v);
        return it == high.end() ? 0 : it->second;
    }

    void adjust(const std::vector<Site>& sites, int delta) {
        for (Site v : sites) {
            int& count = v < low.size() ? low[v] : high[v];
            if (count) --frequencies[count];
            count += delta;
            if (count < 0 || count >= static_cast<int>(frequencies.size()))
                throw std::logic_error("invalid site frequency");
            if (count) {
                ++frequencies[count];
                maximum = std::max(maximum, count);
            } else if (v >= low.size()) {
                high.erase(v);
            }
        }
        while (maximum && frequencies[maximum] == 0) --maximum;
    }
};

void scan(int k, int d) {
    Site shell = Site(1) << k;
    int width = 1 << (k / 2), deadline = 12 * k;
    Window window(width);
    std::vector<std::vector<Site>> ring(width);
    Site deficit = 0, deficit1 = 0, deficit8 = 0, squares = 0, perfect = 0;
    for (Site x = shell; x < 2 * shell + width - 1; ++x) {
        auto& trace = ring[x % width];
        if (x >= shell + width) window.adjust(trace, -1);
        collect_sites(trace, x, d, deadline);
        window.adjust(trace, 1);
        if (x < shell + width - 1) continue;
        Site missing = width - window.maximum;
        deficit += missing;
        deficit1 += width - window.count_at(1);
        deficit8 += width - window.count_at(8);
        squares += missing * missing;
        if (missing == 0) ++perfect;
    }
    std::cout << k << ' ' << d << ' ' << width << ' ' << deficit << ' ' << deficit1
              << ' ' << deficit8 << ' ' << squares << ' ' << perfect << '\n';
}

int main(int argc, char** argv) {
    if (argc != 3) return 2;
    int k = std::stoi(argv[1]), d = std::stoi(argv[2]);
    if (k < 8 || k > 24 || !(d == 1 || d == 5 || d == 7 || d == 13 || d == 61))
        return 2;
    scan(k, d);
}
