#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <tuple>
#include <vector>

using U = std::uint64_t;
struct Block { U slope, entry; };
using Bin = std::tuple<unsigned, unsigned, unsigned>;
using Trace = std::array<U, 32>;

void fill_trace(Trace &trace, U n, int k) {
    trace[0] = n;
    for (int i = 1; i <= k; ++i) {
        n = (n & 1) ? (3*n+1)/2 : n/2;
        trace[i] = n;
    }
}

bool hits_before_endpoint(const Trace &trace, int k, U target) {
    return std::find(trace.begin(), trace.begin()+k, target) != trace.begin()+k;
}

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    int start = std::stoi(argv[1]), end = std::stoi(argv[2]);
    if (start < 3 || end > 31 || start > end) return 2;
    std::vector<std::vector<Block>> tab(13);
    for (unsigned b=0;b<=12;++b) {
        for (U r=0;r<(U(1)<<b);++r) {
            U x=r,a=1;
            for (unsigned j=0;j<b;++j) {
                if (x&1) { x=(3*x+1)/2; a*=3; } else x/=2;
            }
            tab[b].push_back({a,x});
        }
    }
    for (int k=start;k<=end;++k) {
        U N=U(1)<<k;
        auto endpoint=[&](U n) {
            for (int t=k;t>0;t-=12) {
                int b=std::min(t,12);
                Block z=tab[b][n&((U(1)<<b)-1)];
                n=z.slope*(n>>b)+z.entry;
            }
            return n;
        };
        std::vector<U> powers(k+2,1);
        for (int i=1;i<=k+1;++i) powers[i]=3*powers[i-1];
        unsigned length_bits=0;
        U max_endpoint=3*powers[k]-1;
        while (max_endpoint <= (std::numeric_limits<U>::max()>>(length_bits+1))) ++length_bits;
        U length_mask=(U(1)<<length_bits)-1;
        std::map<unsigned,U> lengths;
        std::vector<U> runs;
        runs.reserve(2*N/3);
        Trace paths[2];
        fill_trace(paths[0], N, k);
        U x=endpoint(N);
        unsigned len=1;
        if (x!=1 || paths[0][k]!=x || endpoint(2*N)!=2) throw std::runtime_error("endpoint convention");
        for (U n=N+1;n<=2*N;++n) {
            Trace &left=paths[(n-1)&1], &right=paths[n&1];
            fill_trace(right, n, k);
            U y=endpoint(n);
            if (right[k]!=y) throw std::runtime_error("affine and raw endpoints differ");
            if (y==x) { ++len; continue; }
            // Advance any common pair (i,j) by k-max(i,j). One endpoint
            // then lies on the other trace, for independent clocks in [0,k].
            if (hits_before_endpoint(left,k,y) || hits_before_endpoint(right,k,x))
                throw std::runtime_error("unequal endpoints on intersecting traces");
            if (x>max_endpoint || len>length_mask) throw std::runtime_error("packed field overflow");
            runs.push_back((x<<length_bits)|len);
            ++lengths[len];
            x=y;
            len=1;
        }
        if (len!=1) throw std::runtime_error("last edge did not change");
        std::sort(runs.begin(),runs.end());
        std::map<Bin,U> bins;
        U total=0;
        unsigned odd=0;
        for (std::size_t i=0;i<runs.size();) {
            U value=runs[i]>>length_bits;
            while (powers[odd+1]<=value) ++odd;
            unsigned s=0,t=0;
            do { s+=runs[i]&length_mask; ++t; ++i; }
            while (i<runs.size() && (runs[i]>>length_bits)==value);
            ++bins[{odd,s,t}];
            total+=s;
        }
        if (total!=N) throw std::runtime_error("incomplete shell");
        std::ofstream types("types-"+std::to_string(k)+".tsv");
        types<<"odd\tshell_count\tboundary_count\tlabels\n";
        for (auto const& [bin,number]:bins) {
            auto [a,s,t]=bin;
            types<<a<<'\t'<<s<<'\t'<<t<<'\t'<<number<<'\n';
        }
        std::ofstream hist("lengths-"+std::to_string(k)+".tsv");
        hist<<"run_length\tfrequency\n";
        for (auto const& [length,count]:lengths) hist<<length<<'\t'<<count<<'\n';
        std::cout<<k<<' '<<runs.size()<<' '<<bins.size()<<' '<<lengths.rbegin()->first<<std::endl;
    }
}
