# Lower and upper fractional approximation entropy can differ

For a unitary operator $T$ on a Hilbert space $H$, a finite set $O\subseteq H$, and $\delta>0$, put
$$
a_n(T,O,\delta)=\min\{\dim V:\operatorname{dist}(T^j g,V)<\delta\ \text{for all }g\in O,\ 0\le j<n\}.
$$
Such a finite-dimensional subspace exists since the orbit segment itself spans a candidate. For $0<\alpha<1$, the lower and upper fractional approximation entropies are
$$
\underline h_\alpha(T,O)=\sup_{\delta>0}\liminf_{n\to\infty}n^{-\alpha}a_n(T,O,\delta),\qquad
\overline h_\alpha(T,O)=\sup_{\delta>0}\limsup_{n\to\infty}n^{-\alpha}a_n(T,O,\delta).
$$
[Hölz, Definition 3.2.21 and following paragraph, printed pp. 90–91](https://elekpub.bib.uni-wuppertal.de/ubwhs/download/pdf/8293069#page=97)

**Theorem.** There is a unitary $T$ on a complex separable Hilbert space with $\underline h_\alpha(T,O)=0$ for every finite $O$ and every $0<\alpha<1$. A single unit vector $f$ satisfies $\overline h_\alpha(T,\{f\})=+\infty$ for every $0<\alpha<1$.

**Construction.** Set $m_0=0$ and $m_r=2^{r^2}$ for $r\ge1$. For $m_{r-1}<k\le m_r$ let $\epsilon_k$ be independent fair bits when $r$ is odd, and zero when $r$ is even. Let $\Omega$ be the product probability space of the free bits and set
$$
X=\sum_{k\ge1}2^{-k}\epsilon_k,\qquad H=L^2(\Omega;\mathbb C),\qquad Tg=e^{2\pi i X}g,\qquad f=1.
$$
Multiplication by the conjugate phase is the inverse, so $T$ is unitary. Cylinder functions are dense in $H$, and the finite-coordinate function spaces have finite dimension, so $H$ is separable. Write $m=m_{r-1}$, $M=m_r$, and $X_m=\sum_{k\le m}2^{-k}\epsilon_k$. For $r\ge2$, $m/M=2^{1-2r}\to0$.

**Even blocks.** Fix a nonempty finite $O\subseteq H$ and $\delta>0$. For each $g\in O$ choose a cylinder function $u_g$ with $\|g-u_g\|_2<\delta/3$. For every sufficiently large even $r$, all $u_g$ depend only on the first $m$ digits. These functions generate approximants $e^{2\pi i jX_m}u_g$ in the space $V_m$ of all functions of those digits. This space has dimension at most $2^m$. The zeros on $(m,M]$ imply $0\le X-X_m\le2^{-M}$. Consequently
$$
\|T^j g-e^{2\pi i jX_m}u_g\|_2\le\|g-u_g\|_2+2\pi j\,2^{-M}\|u_g\|_2 .
$$
Take $L=\max(1,\max_{g\in O}\|u_g\|_2)$, $c=\min(1,\delta/(6\pi L))$, and $n=\lfloor c2^M\rfloor$. For each $0\le j<n$ the error is strictly below $2\delta/3$. Eventually $n\ge(c/2)2^M$, so
$$
0\le n^{-\alpha}a_n(T,O,\delta)\le (2/c)^\alpha 2^{m-\alpha M}\longrightarrow0.
$$
This proves the lower limit is zero for every positive tolerance and every fixed $0<\alpha<1$. For the empty set the approximation dimension is always zero.

**Odd blocks.** Let $D=2^{M-m}$ and $n=2^M$. Write $X=X_m+U/2^M+R$, where $U$ is uniform on $\{0,\ldots,D-1\}$ and independent of the pair $(X_m,R)$. Select the times $2^m\ell$ for $0\le\ell<D$. The largest selected time equals $2^M-2^m<n$. Each vector $v_\ell=T^{2^m\ell}1$ has norm one, and for $\ell\ne\ell'$ the inner product contains the factor
$$
\frac{1}{D}\sum_{u=0}^{D-1}\exp(2\pi i(\ell-\ell')u/D)=0.
$$
These $D$ vectors are orthonormal. Fix any $0<\delta<1$ and let $P$ project orthogonally onto an admissible $d$-dimensional subspace. The Pythagorean identity gives $\|Pv_\ell\|_2^2\ge1-\delta^2$. Bessel's inequality applied to each member of an orthonormal basis of the range gives
$$
D(1-\delta^2)\le\sum_{\ell=0}^{D-1}\|Pv_\ell\|_2^2\le d.
$$
Thus $n^{-\alpha}a_n(T,\{1\},\delta)\ge (1-\delta^2)2^{(1-\alpha)M-m}\to+\infty$ along the odd endpoints. The same operator and vector work simultaneously for all exponents in the theorem.

**Standard normalization.** Subadditivity gives a limit for normalization by $n$ (Voiculescu Proposition 7.13). At every even endpoint, the distribution of $X$ is supported in at most $2^m$ intervals of length $2^{-M}$. Their total lengths tend to zero, so the law of the phase is singular. Every vector spectral measure is absolutely continuous with respect to that phase law. The spectral formula therefore gives zero standard operator approximation entropy. [Voiculescu, §7](https://doi.org/10.1007/BF02108329) · [Hauser–Hölz, Proposition 5.2](https://arxiv.org/html/2504.20269#S5)
