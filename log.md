# Development, independent arguments and checks for PC-11399

## Scope and sources

The [question](https://openrsi.foundation/openrsi-physics/commons/p/PC-011399/) was open on December 26, 2026. Searches of accepted contributions and the public issue list by both number formats and the Farey tree subject returned no earlier solution. We read Meiss [1, Questions VII] and [2, pp. 836–837] in the reference list of the [proof](submission/proof.pdf). These include the comparison with both parents. We also checked the small action-gap bound [3, Theorem 3] and the persistence dichotomy for periodic graphs in analytic families [4, Theorem 8]. Related searches on twist maps, periodic invariant graphs and variational barriers did not reveal the two results proved here. We make no exhaustive literature claim.

We use the specified non-strict inequality, including its application to a parent of zero flux at arbitrary depth. In the smooth example we require positive flux at an infinite branching set of nodes. Excluding runs of length three makes it possible simultaneously to keep all the ancestors and separate the resonance bands. The remaining rational speeds include those realized inside such a band on either side of the separatrix. Verifying their minimizing property requires comparison with all competitors, including those that leave the band.

## An independent way to identify the two central orbits

Decrease the smooth construction's common scale further so that $|u|\le2\sqrt{a_c}$ is inside the flat part of each cutoff. Every band is invariant since its edges consist of free trajectories in phase space. Also $H_y$ is strictly increasing from one band edge speed to the other. A trajectory with mean velocity equal to the band center $c$ must therefore be inside that band. In moving coordinates $z$ returns to its original value after $q$ units of time, so $\dot z$ vanishes somewhere. This implies $u=0$ there by strict convexity. The conserved moving energy is thus at most $a_c$ and hence $|u|\le2\sqrt{a_c}$ throughout. It follows that
$$
 \ddot z=2\pi q a_c\sin(2\pi qz).
$$
Multiply by the deviation from the time average and integrate over the period, subtracting the constant force at the average. The Lipschitz bound on the force gives
$$
 \int\dot z^2 \le 4\pi^2 q^2 a_c\int (z-\overline z)^2
      \le4\pi^2 q^4 a_c\int\dot z^2.
$$
The last factor is less than one. Thus the only periodic solutions of that type are the two stationary phases up to shifts. Evaluating their actions gives the same difference $2qa_c$ as the minimax calculation.

As a local check, put $\lambda=2\pi q\sqrt{a_c}$. The one-step variational matrix at either phase has diagonal $C$ and upper right entry $S$, equal respectively to $\cosh\lambda,\sinh(\lambda)/\lambda$ or $\cos\lambda,\sin(\lambda)/\lambda$. Solving for endpoint momenta gives a one-step action Hessian with diagonal $C/S$ and off-diagonal $-1/S$. After periodic assembly its eigenvalues are $2(C-\cos(2\pi j/q))/S$, including $q=1,2$ with repeated indices counted. The replay checks the index and the determinant times $S^q$ against the trace of the monodromy minus two. These are local checks for the central equations and require no choice of a cutoff away from the center.

## Independent analytic counterexample by one parameter

Here is another proof of failure at arbitrary depth, without the random coefficient argument. In the analytic construction set $r=3/2$, $C=\{r\}$ and
$$
 V(x)=\sum_{k\ge1}2^{-k}\cos(2\pi kx).
$$
Take $0<\delta<10^{-4}$. The bounds $|V|\le2$, $|V'|\le13$, $|V''|\le237$, $|h'|\le1$, $|h''|\le2$ ensure twist. Consider either sequence of adjacent daughters with speed $c=m/n=r\pm1/(2n)$. Let $W(s)$ be the minimum with $x_0=s$, $x_n=s+m$. For each minimizing sequence of positions, writing $d_i=x_{i+1}-x_i$ and comparing to the straight path after subtracting the affine function of total displacement gives
$$
 (1/2-2\delta)\sum_i(d_i-r)^2\le (1/2+2\delta)/(4n).
$$
In particular the sum is strictly less than $1/n$. On the entire convex set where the sum is at most $1/n$, the fixed-end Hessian is positive. Indeed let $v$ be a variation vanishing at both ends and $T^2=\sum_i(v_{i+1}-v_i)^2$. Then $\max|v_i|\le\sqrt n T$. Use $\sum h(d_i)\le1/n$, $\sum h'(d_i)^2\le4/n$ and the derivative bounds above. The perturbation in the quadratic form has absolute value at most $(4+52+237)\delta T^2$. Thus the minimizer is unique and nondegenerate. It depends analytically on $s,\delta$ by the implicit function theorem, since the unique critical point in this set stays in its interior. The same holds through zero parameter.

At zero parameter the derivative of $W$ in $\delta$ is $h(c)\sum_i V(s+ic)$, by stationarity. Only harmonics divisible by $n$ survive. In particular the derivative of $W(0)-W(1/(2n))$ is
$$
                    \frac{2nh(c)\,2^{-n}}{1-2^{-2n}}>0 .
$$
For each pair $m,n$ only discretely many parameter values in the open interval can make this difference zero. Choose one parameter avoiding the countable union. Then $W$ is a nonconstant analytic periodic function at every daughter in both sequences, so it has finitely many global minima modulo one. Together with uniqueness for pinned endpoints this gives isolated minima and positive mountain-pass gaps for all adjacent pairs. The parent at $3/2$ still has zero gap. This proof does not require determining the number of minimizing shift classes. The main proof additionally gives a unique class at every other rational speed.

### A finite rational lower test

Put $X^2=\sum_i(d_i-c)^2$. The perturbation sum before multiplication by $\delta$ differs from its straight-path value by at most $\sqrt n(2+13n)X$. This follows by the derivative bounds and $\max_i|x_i-s-ic|\le\sqrt n X$. Optimizing $X^2/2-\delta\sqrt n(2+13n)X$ bounds the possible reduction from the straight action by $\delta^2 n(2+13n)^2/2$. Since $h(c)=1-\exp(-1/(4n^2))\ge1/(8n^2)$,
$$
 W(0)-W(1/(2n))\ge \frac{\delta}{4n 2^n}
                -\frac{\delta^2 n(2+13n)^2}{2}.
$$
With $\delta=2^{-100}$ this is positive for odd $3\le n\le67$. It is inconclusive at $69$. These are lower bounds on differences of pinned minima. We use them only to prove nonconstancy. They are not lower bounds on every mountain-pass gap.

## Recorded tests

* Independent reconstruction of the address by the Euclidean algorithm checks 65,535 mediants and finds 5,167 positive nodes including endpoints through the first 16 levels. Exact rational inequalities using $e>65/24$ verify strict parent comparisons. As negative controls the LLL node violates the proposed spacing if retained, and allowing an amplitude factor of $1/2$ instead of $3/4$ permits an ordering failure at the first mediant.
* Exact rational tests on both analytic rays cover 66 pinned differences and detect loss of the lower test on both next daughters.
* At 110 decimal digits a fixed-end second-difference iteration checks 14 pinned differences against the error estimate, including the last certified denominator. The replay uses the rational expression in $\cos(2\pi x)$ for the geometric Fourier series. The fixed-end stationarity residual is required to be below $10^{-94}$. The displayed ratios to the first-order difference are rounded. These computations and 160 periodic Hessian checks support the analytic arguments above.
