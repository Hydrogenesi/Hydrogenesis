# Appendix A. Formal Notation and Definitions

## A.1 Foundational Objects

Let $\mathcal{M}$ denote the primordial manifold representing the undeveloped origin state, and let $\mathcal{O}\in\mathcal{M}$ denote the origin point, or Cold Fold point. It is a singular point of the fold map, not a singularity in the cosmological sense: the framework's paradigm is the inversion of singularity.

A Fold Map is a smooth map

$$\phi:\mathcal{M}\subset\mathbb{R}^{3}\rightarrow\mathbb{R}^{2}.$$

The fold locus is the critical set

$$\mathcal{F}=\left\lbrace x\in\mathcal{M}\;:\;\operatorname{rank}(d\phi_x)<2\right\rbrace.$$

Away from $\mathcal F$, $\operatorname{rank}(d\phi)=2$. At the origin, $\operatorname{rank}(d\phi_{\mathcal O})<2$, so $\mathcal O\in\mathcal F$. The Cold Fold is identified with the arrested singular fold at $\mathcal O$.

## A.2 Elliptical Geometry

The primordial seam is represented by an ellipse $\Sigma$ with semi-major axis $a$, semi-minor axis $b$ ($a\ge b>0$) and focal distance $c$, where

$$a^{2}=b^{2}+c^{2}.$$

Every point on the seam satisfies $r_1+r_2=2a$, where $r_1$ and $r_2$ are its distances to the two foci. The eccentricity is

$$e=\frac{c}{a}=\sqrt{1-\frac{b^2}{a^2}},\qquad 0\le e<1.$$

## A.3 Fold Angles

| Angle | Definition |
|---|---|
| $\theta=\pi/2$ | Cold Fold: the first attempt of the division, arrested, stuck forever (A.13) |
| $\theta=\pi$ | Full Fold: reached only by the Elliptical (§IX) |
| $\theta=2\pi$ | Closed Cycle |

The term "half-fold" shall not be used. The state at θ = π/2 is the half twist: the Cold Fold is half of the full twist at π, and the nuclei the seam secretes there are half-twisted nuclei. The Elliptical is the completed twist.

There is one division, and its first attempt was arrested. The Cold Fold is that first attempt, and it is stuck. "Stuck" and "arrested" name the same state; there is one such state, not two. The Arrested Division is a Borromean knot: three tori, pairwise unlinked, together inseparable. The stuck state of $\infty_\square$ is this same Cold Fold at $\theta=\pi/2$: approached forever and never completed (A.13).

## A.4 Seam Axis

The primordial seam lies in a plane $\Pi$ with unit normal $\hat e_3\perp\Pi$. Let $\hat e_1\in\Pi$ be the unit vector along the major axis, and let $\hat e_2=\hat e_3\times\hat e_1$.

The normal $\hat e_3$ exists for any seam. Eccentricity adds an in-plane preferred direction. For a circular seam ($a=b$, $e=0$), $\hat e_1$ is undefined because all in-plane directions are equivalent. Any directional asymmetry within $\Pi$ therefore requires $e>0$.

## A.5 Vacuum Torque

The asymmetry-induced torque is treated phenomenologically:

$$\boldsymbol\tau_{\text{vacuum}}=\tau_0(a,e)\;\hat e_3,\qquad \tau_0(a,e)\ge0,\qquad \tau_0(a,0)=0.$$

Here $\tau_0$ is the scalar magnitude and $\boldsymbol\tau_{\text{vacuum}}$ is the torque vector. The sense of rotation is carried by the orientation of $\hat e_3$, which is chosen to match the handedness of the seam. No other functional form is assumed. Future derivations may replace this with a first-principles formulation.

## A.6 Gap Region

The primordial gap region $\mathcal G$ is the finite-volume region separating $M^{+}$ and $M^{-}$ after seam formation, bounded by $\Sigma^{+}=\partial M^{+}$ and $\Sigma^{-}=\partial M^{-}$, with volume

$$V_{\mathcal G}=\operatorname{vol}(\mathcal G),\qquad 0<V_{\mathcal G}<\infty.$$

Physical closure occurs in the limit $V_{\mathcal G}\rightarrow 0$.

## A.7 Angular Momentum Parameters

Let $I$ be the moment of inertia, $\omega$ the angular velocity, and $P=2\pi/\omega$ the rotational period. The total angular momentum is

$$L=I\omega.$$

Let $L_c$ be the critical angular momentum. The dimensionless rotational ratio is

$$\Omega=\frac{L}{L_c},$$

and the Sister Split condition is $\Omega\ge1$.

## A.8 Sister Split Parameters

The Sister Split coupling coefficient is the dimensionless quantity $\kappa>0$. It quantifies how efficiently rotational organization transfers into large-scale bifurcation. Its constitutive form is left unspecified.

The confinement threshold is $\kappa_c=1$: $\kappa\ge1$ holds confinement, giving the Quasar on the nuclear side and the Magnetar on the elliptic side. Which condition selects the Sister Split (through the pulsar), the reset to elliptical or the bounce at pole gathering is still open.

## A.9 AGN Capture Threshold

The critical capture mass is $M_c$. Of the accreting half-twisted nuclei $\{N_i\}$, exactly one is captured per structure: the first to reach $M_c$, with index $i^{\ast}$. The captured nucleus becomes the AGN. Capture, ignition, the onset of EM (the $+$ and $-$ plates) and the start of replication are one event. $M_c$ depends on the model and is treated as an input parameter.

## A.10 Renormalization Operator

The scale-transfer map is $\mathcal R:\mathcal S_n\rightarrow\mathcal S_{n+1}$. It transfers structure between adjacent physical scales while preserving fold topology, so that

$$\mathcal S_{n+k}=\mathcal R^k(\mathcal S_n).$$

The $\mathcal S_n$ are scaled copies of one another. Factoring out size, $\mathcal R$ induces a self-map $R:X\to X$ on shape space $X$ (ellipses up to scale, with coordinate $e$). The Replicating Core ⟐ is a fixed point of this map:

$$R(e^{\ast})=e^{\ast}.$$

Where activation depends on mass (A.9), the map is written $R_M$. Fixed points exist only for $M\ge M_c$: they are born in a saddle-node pair at $M=M_c$, and ⟐ is identified with the stable member $p^{\ast}$.

## A.11 Nuclear Fissility

Fissility is defined everywhere in the framework by the liquid-drop (Myers–Swiatecki) form:

$$x=\frac{Z^2/A}{(Z^2/A)_{\text{crit}}}=\frac{Z^2}{50.883\;A\left(1-1.7826\left(\dfrac{N-Z}{A}\right)^2\right)}.$$

When $x\ge1$, the liquid-drop fission barrier vanishes and the nucleus is unstable against prompt fission.

## A.12 Homogeneous Split State

$$|\Psi_{\text{homogeneous}}\rangle=\frac{1}{\sqrt2}\left(|\Psi_+\rangle+|\Psi_-\rangle\right).$$

Expanding,

$$\langle\Psi|\Psi\rangle=\tfrac12\left(\langle\Psi_+|\Psi_+\rangle+\langle\Psi_-|\Psi_-\rangle\right)+\operatorname{Re}\langle\Psi_+|\Psi_-\rangle,$$

so $\langle\Psi|\Psi\rangle=1$ holds when

$$\langle\Psi_\pm|\Psi_\pm\rangle=1\quad\text{and}\quad\langle\Psi_+|\Psi_-\rangle=0.$$

The component states are assumed to be orthonormal throughout.

## A.13 The Stuck Division

The Cold Fold, the arrested first attempt of the division, is stuck forever at $\theta=\pi/2$ (A.3). The evolution equation of $\infty_\square$ is

$$\frac{d\theta}{dt}=\omega(1-\sin\theta),\qquad \omega>0,\quad \theta(0)=\theta_0\in\left(-\tfrac{3\pi}{2},\tfrac{\pi}{2}\right).$$

Write $\psi=\pi/2-\theta>0$. Since $1-\sin\theta=2\sin^2(\psi/2)$, the exact solution is

$$\cot\frac{\psi(t)}{2}=\cot\frac{\psi_0}{2}+\omega t.$$

The right-hand side grows without bound, so $\psi(t)\to0$ and $\theta(t)\to\pi/2$, while $\theta(t)<\pi/2$ for every finite $t$. The approach is algebraic, not exponential:

$$\frac{\pi}{2}-\theta(t)\simeq\frac{2}{\omega t}\qquad(t\to\infty).$$

The velocity vanishes only at $\theta=\pi/2\ (\mathrm{mod}\ 2\pi)$. This fixed point is semi-stable: it attracts from below and repels from above. Therefore

$$\lim_{t\to\infty}\theta(t)=\frac{\pi}{2},$$

and the arrested first attempt approaches the stuck point but never reaches or crosses it. This formalizes eternal approach without completion: the first attempt of the division is stuck forever.

## A.14 Proof Status: One M-Key

Each refinement has one number, and each number has one subject. Three tiers apply: **✓ verified** within stated assumptions; **✗ assumed**, crossed out until derived; and **open**, still requiring derivation or calibration.

| M | Subject | Status | Open | Where |
|---|---|---|---|---|
| M-10 | Fold geometry: the elliptical seam arising from the rank drop $\operatorname{rank}(d\phi)\vert_{\mathcal O}<2$ | ✗ assumed | Non-degeneracy conditions along the critical set $\mathcal F$ | A.1, A.2, §I |
| M-11 | Gap region: $0<\operatorname{vol}(\mathcal G)<\infty$ by construction; the in-plane direction $\hat e_1$ exists exactly when $e>0$ | ✓ verified | — | A.4, A.6, §II |
| M-12 | Vacuum torque $\boldsymbol\tau_{\text{vacuum}}=\tau_0(a,e)\;\hat e_3$, and the asymmetry driving spin | ✗ assumed | Field equations linking the vacuum measure to $\tau_0(a,e)$ | A.5, §II |
| M-13 | Capture: a saddle-node bifurcation of $R_M$ at $M=M_c$, with ⟐ the stable fixed point $R_M(p^{\ast})=p^{\ast}$ | ✗ assumed | An analytical value of $M_c$ | A.9, A.10, §IV |
| M-14 | Self-similarity $e_i=e$, and the eternal approach of the arrested first attempt to the stuck point $\theta=\pi/2$ | ✓ verified | — | A.10, A.13, §III, §IX |
| M-15 | The T Tauri gate as the First Fork ($T_c$ against $T_{\mathrm{CNO}}$), and its structural equivalence with the threshold at the AGN ($\Omega=L/L_c=1$) | ✗ assumed | A first-principles $L_c$; the correspondence across thirty-six orders of magnitude | A.7, §V, §VIII |
| M-16 | The Elliptical's finite passage, $T_{\text{pass}}\simeq\pi\sqrt{2/(\omega\varepsilon)}$ to leading order as $\varepsilon\to0$; winding 1 for the Elliptical against a normalized displacement of $\tfrac14$ for $\infty_\square$ from $\theta_0=0$ | ✓ verified | — | A.13, §IX |
