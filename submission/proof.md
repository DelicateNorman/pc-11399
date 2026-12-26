---
title: "Prescribing positive flux on a Farey subtree and breaking the ordering at arbitrary depth"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-11399"
---

# Statements

Use the periodic action and the parent-mediant inequality of [PC-11399](https://openrsi.foundation/openrsi-physics/commons/p/PC-011399/), as motivated by Meiss [1,2]. We work on the full cylinder with positive twist and a generating function periodic under simultaneous unit translation. We give two results.

* There are $C^\infty$ maps with $\Phi$ nonincreasing on the Farey tree of $[1,2]$. In the examples below, exponentially many nodes per level have strictly positive flux, strictly smaller than the flux of either parent. The positive values are independently adjustable within bounds.
* Real analyticity does **not** imply the inequality at all sufficiently deep levels. There are analytic maps with a unique minimizing orbit up to shifts and strictly positive flux at **every rational except** $3/2$, where the minimizers fill a circle. Both endpoints of $[1,2]$ have positive flux. Every level after insertion of $3/2$ has violations on both sides of it.

The second assertion uses a fixed parent, as allowed in the question. It says nothing about eventual comparisons restricted to triples with all three denominators tending to infinity, or to a particular standard map. The first assertion is about the chosen tree. It allows zero flux away from the selected nodes.

# The smooth class

## A separated subtree

Begin with $1/1$ and $2/1$. Label the first mediant by the empty word. Appending L or R means taking the mediant in the left or right child interval. Select the endpoints and all words with no run of three equal letters. Call the selected rationals $S$. Every selected mediant has selected parents since the endpoints in the construction of a word are roots or earlier prefixes. There are exponentially many selected words of length $k$, as is seen already by concatenating arbitrarily chosen LR and RL blocks and appending L for odd $k$.

For $c=p/q\in S$ in lowest terms, every other member of $S$ is at distance at least $1/(4q^2)$ from $c$. Indeed, consider either adjacent interval at the insertion of $c$, with other endpoint $a/b$ where $b\le q$. For a root just use the starting interval. The successive mediants retaining $c$ as endpoint are
$$
                  \frac{a+jp}{b+jq},\qquad j=1,2,3,\ldots .
$$
From the first such mediant to the fourth requires three consecutive choices in the direction of $c$. Thus the open interval between $c$ and the third contains no selected node. The third has distance $1/[q(b+3q)]$. Points beyond the original adjacent intervals are farther away.

In particular the closed momentum bands with centers $c$ and radii
$$
                         w_q=\frac{1}{20q^2}
$$
are disjoint, since each radius is at most one fifth the distance to the other center.

## A global Hamiltonian and its generating function

Choose a smooth cutoff $0\le\chi\le1$ supported in $(-1,1)$ and identically one near zero. For each $c=p/q\in S$ choose
$$
            (3/4)\eta e^{-q}\ \le a_c\le\ \eta e^{-q}
$$
where $\eta>0$ will be sufficiently small, and put
$$
 H(t,x,y)=\frac{y^2}{2}+
   \sum_{c=p/q\in S} a_c\,\chi((y-c)/w_q)\cos(2\pi(qx-pt)).
                                                                    \tag{1}
$$
The series of derivatives of each fixed order converges uniformly since $p\le2q$, all differentiation costs grow polynomially in $q$ and there are at most $q+1$ terms at each denominator. This includes accumulation points of bands. The Hamiltonian is periodic of period one in time and position. Its flow is complete by bounded momentum force. The map will be its time-one map.

Take $\eta$ small enough that $1/2<H_{yy}<2$ and the Legendre transform $\mathcal L(t,x,v)=\sup_y(yv-H)$ has $(x,v)$ Hessian within $1/4$ in operator norm of $\operatorname{diag}(0,1)$. This follows uniformly by implicit differentiation at $H_y=v$, since $H_{xx},H_{xy},H_{yy}-1$ are uniformly $O(\eta)$. Require also $a_c<w_q^2/2$ and $8\pi^2 a_c q^4<1$ for every $c$, possible by exponential decay.

Here are details ensuring the action convention. The time-one variational matrix is uniformly close to that of free motion, by the linearized flow equation with a uniformly $O(\eta)$ perturbation over unit time. Decrease $\eta$ to make $\partial x'/\partial y>1/2$. Thus each pair of lifted endpoints determines exactly one trajectory over a unit interval. Its action is the minimum for these endpoints. Indeed for a variation $h$ vanishing at both ends the second variation is at least
$$
            \tfrac34\int \dot h^2-\tfrac14\int h^2
                       \ge\tfrac12\int \dot h^2
$$
by Cauchy-Schwarz on a unit interval. Apply this along the interpolation between any competitor and the extremal. The unit-interval minimum defines a smooth generating function $L(x,x')$ by smooth dependence on the endpoints. Endpoint variation gives $dL=y'\,dx'-y\,dx$, so the map is exact area preserving, $L_{12}=-1/(\partial x'/\partial y)<0$ and $L(x+1,x'+1)=L(x,x')$. Periodicity in time allows the same $L$ on every integer step. Thus a discrete configuration has action equal to the sum of the actions along its piecewise extremal interpolation.

## Flux at a band center

Fix $c=p/q$. Write $z=x-ct$, $u=y-c$ and
$$
 K=H(t,z+ct,c+u)-c(c+u)+c^2/2,\qquad
 G(t,z,v)=\mathcal L(t,z+ct,v+c)-c(v+c)+c^2/2.
$$
These are Legendre dual in $u,v$. The action change at fixed endpoints is constant. Throughout the band $|u|\le w_q$,
$$
 K=u^2/2+a_c\chi(u/w_q)\cos(2\pi q z).
$$
At $u=0$ we have $K_u=0$. **Globally**, $K_{uu}\le2$, so $K(t,z,u)\le a_c\cos(2\pi qz)+u^2$ even on other bands. Hence
$$
 G(t,z,0)=-a_c\cos(2\pi qz),\qquad
 G(t,z,v)\ge v^2/4-a_c\cos(2\pi qz).                               \tag{2}
$$
The transformed minimum over a period $q$ with zero net change of $z$ is $-q a_c$, attained only by $z\equiv j/q$. Since $p,q$ are coprime these give one orbit up to shifts. Adjacent configurations have initial positions $0,1/q$ up to translation by $j/q$.

A path of discrete configurations between these adjacent minima passes through an initial position $z(0)=1/(2q)$. Put $h=z-1/(2q)$ along the interpolated trajectory there. Both endpoints of $h$ vanish. By (2) and $1-\cos \theta\le\theta^2/2$ its transformed action is at least
$$
 q a_c+\tfrac14\int_0^q\dot h^2\,dt
           -2\pi^2a_c q^2\int_0^q h^2\,dt\ \ge\ q a_c ,
$$
using $\int h^2\le q^2\int\dot h^2$ and our smallness choice. Conversely, take the path with positions $x_j=s+cj$, $0\le s\le1/q$. These configurations are ordered and lie between the minima. The constant-$z$ competitors give actions at most $q a_c$ after transformation. At the midpoint the bound is attained by the actual equilibrium in moving coordinates. This proves the mountain-pass value and gives
$$
                             \Phi(c)=2q a_c .                         \tag{3}
$$

## All other rational speeds

For a rational speed $\rho=m/n$ outside the open bands, $y=\rho$ gives straight motion with $H=\rho^2/2$ and $H_y=\rho$. The inequality $\mathcal L\ge\rho v-\rho^2/2$ calibrates it, i.e. gives a common lower bound on the periodic action attained at every initial position. Its flux is zero.

For $\rho$ strictly in a band around $c=p/q$ but different from $c$, take the moving coordinates of that band. For each $a_c<E<w_q^2/2$ there are two graphs $u=U_\pm(z)$ with $K=E$, one on each side of zero, by strict convexity and the values at zero and the band edges. They have period $1/q$. Their flow has $\dot z=K_u(z,U_\pm(z))$ of constant nonzero sign. Its mean velocity is
$$
 \pm\frac{1}{qP_\pm(E)},\qquad
 P_\pm(E)=\int_0^{1/q}\frac{dz}{|K_u(z,U_\pm(z))|}.
$$
These continuous velocities tend to $\pm w_q$ at the outer energy by the free motion near the band edges. They tend to zero at the inner energy. Indeed near $z=0$ and $E\downarrow a_c$ the roots lie in the plateau of the cutoff by strict convexity and continuity, and the integrand is $[2(E-a_c\cos(2\pi q z))]^{-1/2}$, with divergent limiting integral.

Choose the graph $U$ giving velocity $\rho-c$. Over $n$ units of time the displacement in $z$ is exactly $m-cn$ from every initial point, since this is an integral number of signed spatial periods and one period takes the same time from every point. The graph returns at every integer time in the original variables by its $1/q$ periodicity. For any competitor the inequality
$$
                       G(t,z,\dot z)\ge U(z)\dot z-E
$$
holds even if the competitor leaves the band. Its integral over $n$ units is bounded below by the same number for all initial points since the displacement is fixed and spans whole spatial periods. The graph trajectories attain equality. They fill an invariant circle with minimizing configurations. Thus $\Phi(\rho)=0$ here as well.

For a selected daughter of denominator $Q$ and a parent of denominator $q<Q$, formula (3) gives a ratio at most $(4/3)(Q/q)e^{q-Q}$. Since $Qe^{-Q}$ is decreasing for $Q\ge1$, this is at most $4(1+1/q)/(3e)\le8/(3e)<1$. For unselected daughters the claim follows from zero flux. This proves the first statement.

# Analytic maps with prescribed rational zeros

In fact let $C$ be **any nonempty finite set of rationals**. Put
$$
 h(d)=\prod_{r\in C}(1-e^{-(d-r)^2}),\qquad
 L(x,x')=d^2/2+\delta h(d)V(x),\qquad d=x'-x ,
$$
where
$$
 V(x)=A_0+\sum_{k\ge1}2^{-k}
         (A_k\cos(2\pi kx)+B_k\sin(2\pi kx)).
$$
Take all coefficients independently uniform in $[-1,1]$. Every choice gives a real analytic function, by uniform convergence on smaller strips $|\operatorname{Im}x|<(\log 2)/(2\pi)$. Both $V,V'$ are uniformly bounded over choices, as are $h,h',h''$ on the real axis. Take fixed $\delta>0$ so small that
$$
  \delta\|V\|_\infty<1/2,\qquad
  L_{12}=-1+\delta(h'V'-h''V)<-1/2
$$
uniformly. Since $-L_1$ and $L_2$ both equal $d+O(1)$, the generating relations define a global analytic diffeomorphism with positive twist, exact area preservation and the full twist interval. The generating function has the required simultaneous periodicity.

For $r\in C$, use $0\le h(d)\le(d-r)^2$. This gives
$$
 L(x,x')-rd+r^2/2\ \ge\ (1/2-\delta\|V\|_\infty)(d-r)^2 .
$$
The straight configurations of increment $r$ minimize at that rotation and fill $y=r$, since $h(r)=h'(r)=0$. Moreover, if any orbit has **one** increment $r$, the momenta at both ends of the step equal $r$, forcing the whole orbit onto this circle by invertibility. Thus for another rotation outside $C$ all weights $h(d)$ on a periodic orbit are strictly positive.

## Selecting unique minimizers simultaneously

Fix a reduced rational $m/n\notin C$. Periodic minimizers exist by coercivity with $x_0$ restricted modulo one. All lie in a common compact set in these coordinates, uniformly in the coefficients, by comparison with straight motion and the uniform bound on the perturbation.

The minimum action is concave in each coefficient separately, as an infimum of affine functions. For fixed values of the other coefficients it is differentiable in that one coefficient except on a null set. By independence and Fubini, with probability one it has every such partial derivative simultaneously for every rational under consideration. Measurability follows from continuity of the minimum in the product of coefficient intervals by the uniform series tails and compact minimization, with derivatives tested by difference quotients. Only countably many conditions are used.

At such coefficients, every minimizer gives the same slope in each direction. Indeed, holding that configuration fixed gives an affine upper support touching the minimum. The slopes are precisely $\delta$ times the constant and the correspondingly scaled real Fourier moments of the measure
$$
              \sum_{j=0}^{n-1} h(x_{j+1}-x_j)\,\delta_{x_j\bmod 1}.
$$
Thus the measure is identical for all minimizers, by uniqueness of Fourier moments (or interpolation on the finite union of their supports). All its weights are positive, so any two minimizers have a common projected position after a shift in time.

For clarity, two minimizing configurations sharing one lifted position at the same time are identical. Their componentwise minimum and maximum are again periodic minimizers. Indeed sorting both ends of each bond cannot increase the sum of the two actions, by integrating $L_{12}<0$ on the rectangle between crossed endpoints. At a common coordinate the componentwise minimum touches each configuration from below. The stationarity equation
$$
             L_2(x_{j-1},x_j)+L_1(x_j,x_{j+1})=0
$$
is strictly decreasing in each neighbor at that fixed coordinate, forcing equality at both neighbors. Propagate in both directions. Time shifts and integer translations preserve the problem, so the common projected position proves uniqueness up to shifts.

Consequently the minimizing lifts are isolated. In fact they are finitely many modulo integer translation. For any adjacent pair, a small sphere in the $n$ configuration coordinates about the first contains no minimum on its surface and excludes the second. Compactness gives a strictly positive action gap on that surface. Every connecting path crosses it. By the mountain-pass definition this gives $\Phi(m/n)>0$.

The probability-one argument supplies a **single deterministic analytic map** with these conclusions for all rationals simultaneously. Taking $C=\{3/2\}$, the successive daughters adjacent to $3/2$ on the two sides are
$$
              \frac{1+3j}{1+2j},\qquad\frac{2+3j}{1+2j},
                         \qquad j=1,2,\ldots .
$$
Each has positive flux and a zero-flux parent. This disproves eventual ordering. It is consistent with exponentially small upper bounds near resonant invariant curves such as [3, Theorem 3] under that theorem's hypotheses. Related general results on persistence of periodic graphs for analytic families include [4, Theorem 8]. The argument above directly preserves the specified circles while selecting unique minimizing orbits at the remaining rational rotations.

# References

1. J. D. Meiss, [Thirty Years of Turnstiles and Transport](https://arxiv.org/abs/1501.04364), Questions VII.
2. J. D. Meiss, [Symplectic maps, variational principles, and transport](https://chaosbk.physics.gatech.edu/library/Meiss92.pdf), especially pp. 825–826 and 836–837.
3. P. Martín, R. Ramírez-Ros and A. Tamarit-Sariol, [On the length and area spectrum of analytic convex domains](https://web.mat.upc.edu/rafael.ramirez/res/pdf/nonlinearity16.pdf), Theorem 3.
4. C. Fierobe and A. Sorrentino, [On the existence of periodic invariant curves for analytic families of twist maps and billiards](https://arxiv.org/abs/2407.17090v1), Theorem 8.
