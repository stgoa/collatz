---
id: matomaki-radziwill-short-interval-norms
kind: source
title: Matomäki and Radziwiłł on integer norms in short intervals
status: cited
citation: >
  Kaisa Matomäki and Maksym Radziwiłł, Multiplicative functions in short
  intervals II, arXiv:2007.04290v1, 8 July 2020, Section 1.3,
  especially equation (5) and Theorems 1.4 and 1.5.
url: https://arxiv.org/abs/2007.04290v1
created: 2026-12-08
tags: [short-intervals, norm-forms, analytic-number-theory]
---

# Matomäki and Radziwiłł on integer norms in short intervals

## Citation

Kaisa Matomäki and Maksym Radziwiłł, *Multiplicative functions in short intervals II*, arXiv:2007.04290v1, 8 July 2020. Matomäki's publication list identifies this work as a preprint. [Version record](https://arxiv.org/abs/2007.04290v1) · [Author's publication list](https://users.utu.fi/ksmato/publications/)

## What we use

Fix a number field $K$. Let $\mathcal N_K$ consist of the positive integers $N_{K/\mathbb Q}(\alpha)$ for $\alpha\in\mathcal O_K$, counting each integer once regardless of its number of representations. Equation (5) defines the density scale

$$
\delta_K(X)=\prod_{\substack{p\le X,\ p\ {\rm prime}\\
     p\ne N\mathfrak a\ \text{for every nonzero integral ideal }\mathfrak a
                        \text{ of }\mathcal O_K}}
             (1-1/p).
$$

Thus the finite Euler product tests ideal norms at primes, while the interval count tests norms of elements. For $2\le h_0\le X$, $0<\epsilon<1/1000$ and $H=h_0/\delta_K(X)$, Theorem 1.4 gives

$$
\left|\#\bigl(\mathcal N_K\cap(x,x+H]\bigr)-C_K h_0\right|
   \le \epsilon h_0
$$

outside an exceptional set of $x\in[X,2X]$ of size $O_K(Xh_0^{-c\epsilon^\kappa})$. Here $C_K,c,\kappa>0$ depend only on $K$. In particular, at fixed $\epsilon$ this saves a positive power of the expected count scale $h_0$. The estimate is unconditional. [Section 1.3, equations (5) and (7)](https://arxiv.org/pdf/2007.04290#page=5)

## How it is checked

The definition of the represented integers and the Euler product are on manuscript page 4. The two-sided interval estimate is Theorem 1.4 on page 5. Theorem 1.5(i) gives a sharper exceptional-set bound for an interval count below a sufficiently small fraction of $h_0$. Theorem 1.5(ii) bounds the gap moment of order $\gamma$ for the increasing sequence of positive norm values for $1\le\gamma<3/2$ unconditionally. Its extension to $\gamma<2$ assumes the Riemann hypothesis for all Hecke $L$-functions. [Definitions](https://arxiv.org/pdf/2007.04290#page=4) · [Both short-interval theorems](https://arxiv.org/pdf/2007.04290#page=5)

## History

On 2026-12-08 we checked Theorem 1.7, equation (11), and Definition 1.6
in the same preprint. For a 1-bounded multiplicative function, the
short mean outside the specified exceptional set of **integer** anchors
is approximated by a long twisted mean times a local integral. The
twist has absolute value at most $X$. The error, exception count and
constants are uniform in the function. This uniformity allows the
function to vary with the sampled octave. [Theorem 1.7](https://arxiv.org/pdf/2007.04290v1#page=7)
