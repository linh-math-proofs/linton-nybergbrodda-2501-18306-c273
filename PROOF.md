# Counterexamples to a Conjecture on the Derived Series of One-Relator Groups

- **Author:** Linh V. H. Le (`Unaffiliated, USA`, ORCID `0009-0009-4743-5806`)
- **Repository:** <https://github.com/linh-math-proofs/linton-nybergbrodda-2501-18306-c273>
- **Source problem:** arXiv:2501.18306
- **Zenodo DOI:** <https://doi.org/10.5281/zenodo.24968895>
- **Palomar Registry (Lean-verified):** [PALOMAR-2026-12-18-000081](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000081&version=1)
- **Canonical files:** [`RESEARCH_NOTE.pdf`](RESEARCH_NOTE.pdf) · [`RESEARCH_NOTE.tex`](RESEARCH_NOTE.tex) · [`CITATION.cff`](CITATION.cff)

---
## Abstract

Linton (*Bull.\ Lond.\ Math.\ Soc.*\ 2026, Conjecture~4.8; restated in Linton and Nyberg-Brodda, `arXiv:2501.18306`, Conjecture~2.7.3) conjectured that for every one-relator group $G = F/\ncl{w}{F}$ there exists $r \in F$ such that $w \in r[\ncl{r}{F}, \ncl{r}{F}]$ and $G^{(\omega+1)} = G^{(\omega)} = \ncl{r}{G}$. We construct two explicit torsion-free two-generator counterexamples. The first has the length-$14$ relator $w = a t a^4 t^{-1} a t a^{-4} t^{-1}$, lifted from a bicyclic unit in $\mathbb{Z}[C_2 * \mathbb{Z}]^\times$: the resulting group $G$ satisfies $G^{(\omega+1)} = G^{(\omega)} = \ncl{a^2}{G} \ne 1$ and $G/G^{(\omega)} \cong C_2 * \mathbb{Z}$, yet no witness $r \in F(a,t)$ exists. The second is the Baumslag--Gersten group $\BG(1,3) = \langle a,t \mid [tat^{-1}, a] = a^2 \rangle$, which we show is not residually solvable and likewise admits no witness~$r$. The disproof via Theorem~(thm:bicyclic) is also computer-checked in Lean using only standard axioms.

## Introduction and main results

Building on Baumslag's theorem that positive one-relator groups are residually solvable~\cite{Bau71} (recently extended to partially positive relators by Koch-Hyde, O'Connor, and Olive~\cite{KHOO26}), Linton~\cite[Theorem~1.1]{Lin26} proved that the rational derived series of every one-relator group $G = F/\ncl{w}{F}$ stabilizes at step~$\omega$: there exist $r \in F$ and $k \ge 1$ such that $w \in r^k[\ncl{r}{F}, \ncl{r}{F}]$ and $G_{\mathbb{Q}}^{(\omega+1)} = G_{\mathbb{Q}}^{(\omega)} = \ncl{r}{G}$. Combining Lyndon's identity theorem~\cite{Lyn50} with Strebel's theorem on $E$-groups~\cite[Theorem~A]{Str74}, Linton deduced the integral analogue with $k = 1$ whenever $H^2(G) = 0$~\cite[Corollary~4.7]{Lin26}, and conjectured that this cohomological restriction can be removed~\cite[Conjecture~4.8]{Lin26}, restated as Conjecture~2.7.3 of Linton and Nyberg-Brodda~\cite[Section~2.7.1]{LNB25}:

\medskip
\noindent**Conjecture~2.7.3 (\cite[Section~2.7.1]{LNB25**; \cite[Conjecture~4.8]{Lin26}).}
*Let $G = F/\ncl{w*{F}$ be a one-relator group. There is a word $r \in F$ such that $w \in r[\ncl{r}{F}, \ncl{r}{F}]$ and $G^{(\omega+1)} = G^{(\omega)} = \ncl{r}{G}$. In particular, the maximal residually solvable quotient of $G$ is the one-relator group $F/\ncl{r}{F}$.}
\medskip

Throughout, we use the commutator convention $[x,y] = x y x^{-1} y^{-1}$, write $[A,B] = \langle [x,y] : x \in A,\, y \in B \rangle$, and define the derived series by $G^{(0)} = G$, $G^{(n+1)} = [G^{(n)}, G^{(n)}]$ ($n \ge 0$), $G^{(\omega)} = \bigcap_{n \ge 0} G^{(n)}$, and $G^{(\omega+1)} = [G^{(\omega)}, G^{(\omega)}]$. For $S \subseteq H$, $\ncl{S}{H}$ denotes the normal closure of $S$ in~$H$, and for $G = F/\ncl{w}{F}$ we write $q \colon F \twoheadrightarrow G$ for the canonical projection (and $\ncl{q(r)}{G}$ where the conjecture writes $\ncl{r}{G}$). A group $G$ is *residually solvable* if $G^{(\omega)} = 1$.

We refute Conjecture~2.7.3 with two independent torsion-free two-generator counterexamples.

**Theorem.** 
Let $F = F(a,t)$ be the free group on $\{a,t\}$, let
\[
  w = a t a^4 t^{-1} a t a^{-4} t^{-1} \in F,
\]
and set $G = F/\ncl{w}{F}$. Then:

- there is no $r \in F$ satisfying both $r^{-1} w \in [\ncl{r}{F}, \ncl{r}{F}]$ and $G^{(\omega)} = \ncl{q(r)}{G}$;

- $G$ is torsion-free, $G^{(\omega+1)} = G^{(\omega)} = \ncl{q(a^2)}{G} \ne 1$, and $G/G^{(\omega)} \cong C_2 * \mathbb{Z}$.

In particular, Conjecture~2.7.3 of~\cite{LNB25} (Conjecture~4.8 of~\cite{Lin26}) is false.

**Theorem.** 
Let $F = F(a,t)$, $b = t a t^{-1}$, $w_{\BG} = [b,a]a^{-2} = t a t^{-1} a t a^{-1} t^{-1} a^{-3} \in F$, and let $G = \BG(1,3) = F/\ncl{w_{\BG}}{F} = \langle a,t \mid b a b^{-1} = a^3 \rangle$. Setting $c = b^{-1} a b$ and $g = [[a, t c t^{-1}], a]$ in~$G$:

- $g \in G^{(\omega)} \setminus \{1\}$, so $\BG(1,3)$ is not residually solvable;

- there is no $r \in F$ satisfying both $r^{-1} w_{\BG} \in [\ncl{r}{F}, \ncl{r}{F}]$ and $G^{(\omega)} = \ncl{q(r)}{G}$.

\noindent**Mechanism of failure and roadmap.**
Linton's proof for the rational derived series~\cite{Lin26} relies on the fact that each successive quotient $G_n = G/G_{\mathbb{Q}}^{(n)}$ is locally indicable, hence right-orderable by the Burns--Hale theorem~\cite{BH72}, so $\mathbb{Q}[G_n]$ has the unique-product property~\cite[Lemma~4.5]{Lin26}. In particular, $\mathbb{Z}[G_n]$ has only trivial units $\pm h$ ($h \in G_n$)~\cite{Hig40}, forcing any single generator of a relation module $N/[N,N]$ to be a signed translate of the base relator. For the ordinary derived series when $H^2(G) \ne 0$, the maximal residually solvable quotient $Q = F/\ncl{r_*}{F}$ can have torsion, and $\mathbb{Z}[Q]^\times$ acquires non-trivial *bicyclic units*~\cite{RS91}. Specifically, for $Q = \langle \bar{a}, \bar{t} \mid \bar{a}^2 = 1 \rangle \cong C_2 * \mathbb{Z}$, the element
\[
  u = 1 + (\bar{a}-1)\bar{t}(1+\bar{a}) \in \mathbb{Z}[Q]^\times
\]
is a unit with inverse $u^{-1} = 1 - (\bar{a}-1)\bar{t}(1+\bar{a}) = 1 + \bar{t} + \bar{t}\bar{a} - \bar{a}\bar{t} - \bar{a}\bar{t}\bar{a}$, because $(1+\bar{a})(\bar{a}-1) = \bar{a}^2 - 1 = 0$. On the relation module $N/[N,N]$ of $N = \ncl{a^2}{F}$, the generator $\bar{a}$ acts trivially on $\overline{a^2}$, so $u \cdot \overline{a^2} = (1 + 2\bar{a}\bar{t} - 2\bar{t})\,\overline{a^2}$, which lifts to the cyclically reduced length-$14$ relator $w = (at)a^4(at)^{-1} \cdot a^2 \cdot t a^{-4} t^{-1}$ of Theorem~(thm:bicyclic).

In Section~(sec:thm1), lifting $u^{-1}$ yields an exact two-commutator identity proving $q(a^2) \in G^{(\omega)}$ (Lemma~(lem:two-comm)); Magnus's Freiheitssatz~\cite{Mag30} and the $a$-exponent sum then force any witness $r$ to be conjugate to $a^2$ without computing $G/G^{(\omega)}$ (Lemma~(lem:freiheit)); and a finite degree-$9$ permutation representation into $(\mathbb{Z}/3\mathbb{Z}) \wr S_3 \le \Sym((\mathbb{Z}/3\mathbb{Z})^2)$ separates $w$ from every conjugate of $a^2$ modulo $[N,N]$. Part~(ii) of Theorem~(thm:bicyclic) follows from the torsion theorem of Karrass, Magnus, and Solitar~\cite{KMS60}, an explicit surjection $G \twoheadrightarrow S_8$, and the residual solvability of $C_2 * \mathbb{Z} \cong F_2 \rtimes C_2$~\cite{Mag35}. Notice that Theorem~(thm:bicyclic) satisfies $G^{(\omega+1)} = G^{(\omega)} = \ncl{q(a^2)}{G}$, showing that the coset condition $w \in r[\ncl{r}{F},\ncl{r}{F}]$ fails even when the derived series stabilizes at~$\omega$ with a one-relator maximal residually solvable quotient.

In Section~(sec:thm2), we settle $\BG(1,3)$, the smallest open member of the Baumslag--Gersten family $\BG(1,n) = \langle a,t \mid [a^t,a] = a^{n-1} \rangle$ discussed in~\cite[Section~2.7.1]{LNB25}. In any solvable quotient of $\BG(1,3)$, the image of $a$ has finite order coprime to~$3$, killing $g$, whereas Britton's lemma~\cite{Bri63} in the HNN presentation over $\BS(1,3)$ shows $g \ne 1$ (Lemma~(lem:bg13-nonrs)). Conversely, an explicit solvable quotient $Q_8 \rtimes C_3$ separates all ten prefixes of $w_{\BG}$, so Weinbaum's theorem~\cite{Wei72} and Fox derivations~\cite{Fox53} force any candidate $r$ to be conjugate to $w_{\BG}$, contradicting $g \in G^{(\omega)} \setminus \{1\}$.

## Proof of Theorem~(thm:bicyclic
)

Throughout this section, let $F = F(a,t)$, $N = \ncl{a^2}{F} \trianglelefteq F$, $q \colon F \twoheadrightarrow G = F/\ncl{w}{F}$, and $H = \ncl{q(a^2)}{G} \trianglelefteq G$. For each $g \in F$, set $X_g = g a^2 g^{-1} \in N$, so that $X_{ga} = X_g$ and $X_g^k = g a^{2k} g^{-1}$ for all $k \in \mathbb{Z}$. Direct free reduction in~$F$ gives
\begin{equation}
  w = (at)\,a^4\,(at)^{-1} \cdot a^2 \cdot t\,a^{-4}\,t^{-1} = X_{at}^2\, X_1\, X_t^{-2} \in N.
\end{equation}

Lifting the inverse bicyclic unit $u^{-1} = 1 + \bar{t} + \bar{t}\bar{a} - \bar{a}\bar{t} - \bar{a}\bar{t}\bar{a}$ to five conjugates of $w^{\pm 1}$ expresses $a^2$ modulo $\ncl{w}{F}$ as a product of two commutators in~$N$.

**Lemma.** 
Set $W_1 = w$, $W_t = t w t^{-1}$, $W_{ta} = (ta) w (ta)^{-1}$, $W_{at}^{-1} = (at) w^{-1} (at)^{-1}$, and $W_{ata}^{-1} = (ata) w^{-1} (ata)^{-1}$ in $F(a,t)$. Then
\begin{equation}
  W_{at}^{-1} W_{ata}^{-1} W_1 W_{ta} W_t = [X_{at^2}^2,\, X_{at}^{-1}] \cdot a^2 \cdot [X_t^{-1},\, X_{t^2}^2].
\end{equation}
In particular, $H = [H,H]$ and $q(a^2) \in H \le G^{(\omega)}$.

**Proof.** 
Conjugating~(eq:w-decomp) gives $W_1 = X_{at}^2 X_1 X_t^{-2}$, $W_t = X_{tat}^2 X_t X_{t^2}^{-2}$, and $W_{at}^{-1} = X_{at^2}^2 X_{at}^{-1} X_{atat}^{-2}$. Using $X_{ta} = X_t$ and $t a^2 t = (t a^2 t^{-1}) t^2 = X_t t^2$, we have $X_{ta^2 t}^2 = X_t X_{t^2}^2 X_t^{-1}$ and therefore
\[
  W_{ta} = X_{ta^2 t}^2 X_{ta} X_{tat}^{-2} = (X_t X_{t^2}^2 X_t^{-1}) X_t X_{tat}^{-2} = X_t X_{t^2}^2 X_{tat}^{-2}.
\]
Similarly, $X_{ata} = X_{at}$ and $a t a^2 t = (a t a^2 t^{-1} a^{-1}) a t^2 = X_{at} a t^2$ yield $X_{ata^2 t}^{-2} = X_{at} X_{at^2}^{-2} X_{at}^{-1}$, whence
\[
  W_{ata}^{-1} = X_{atat}^2 X_{ata}^{-1} X_{ata^2 t}^{-2} = X_{atat}^2 X_{at}^{-1} (X_{at} X_{at^2}^{-2} X_{at}^{-1}) = X_{atat}^2 X_{at^2}^{-2} X_{at}^{-1}.
\]
Multiplying $W_{at}^{-1}$ and $W_{ata}^{-1}$ cancels $X_{atat}^{\pm 2}$ in the middle, giving
\[
  W_{at}^{-1} W_{ata}^{-1} = X_{at^2}^2 X_{at}^{-1} X_{at^2}^{-2} X_{at}^{-1} = [X_{at^2}^2,\, X_{at}^{-1}]\, X_{at}^{-2},
\]
while multiplying $W_{ta}$ and $W_t$ cancels $X_{tat}^{\pm 2}$ directly, giving $W_{ta} W_t = X_t X_{t^2}^2 X_t X_{t^2}^{-2}$ and hence
\[
  X_t^{-2} W_{ta} W_t = X_t^{-1} X_{t^2}^2 X_t X_{t^2}^{-2} = [X_t^{-1},\, X_{t^2}^2].
\]
Combining these two products with $W_1 = X_{at}^2 a^2 X_t^{-2}$ cancels $X_{at}^{\pm 2}$ and establishes~(eq:two-comm).

Applying $q \colon F \twoheadrightarrow G$ to~(eq:two-comm), the left-hand side maps to~$1$ while every $q(X_g)$ lies in $H = q(N)$, so both commutators on the right-hand side map into $[H,H]$. Hence $q(a^2) \in [H,H]$. Since $[H,H]$ is characteristic in $H \trianglelefteq G$, it is normal in~$G$, so $H = \ncl{q(a^2)}{G} \le [H,H] \le H$. Induction on $n \ge 0$ immediately gives $H \le G^{(n)}$ for all~$n$, whence $q(a^2) \in H \le G^{(\omega)}$.

Because the coset condition fixes the $a$-exponent sum of any witness~$r$ while Lemma~(lem:two-comm) forces $a^2 \in \ncl{r}{F}$, Magnus's Freiheitssatz determines $r$ up to conjugacy without requiring the identification of $G/G^{(\omega)}$.

**Lemma.** 
Suppose $r \in F(a,t)$ satisfies $r^{-1} w \in [\ncl{r}{F}, \ncl{r}{F}]$ and $G^{(\omega)} = \ncl{q(r)}{G}$. Then $r = g a^2 g^{-1}$ for some $g \in F(a,t)$, and consequently $\ncl{r}{F} = N$.

**Proof.** 
Set $M = \ncl{r}{F}$ and let $\expa \colon F(a,t) \to \mathbb{Z}$ be the homomorphism with $\expa(a) = 1$ and $\expa(t) = 0$. Since $r^{-1} w \in [M,M] \le [F,F] \le \ker(\expa)$, we have $\expa(r) = \expa(w) = 2$. Also, $r^{-1} w \in [M,M] \le M$ implies $w \in M$, so $\ker(q) = \ncl{w}{F} \le M$ and $q^{-1}(\ncl{q(r)}{G}) = M$. By Lemma~(lem:two-comm), $q(a^2) \in G^{(\omega)} = \ncl{q(r)}{G}$, so $a^2 \in M$.

Let $r_0 = g^{-1} r g$ ($g \in F$) be a cyclically reduced conjugate of~$r$. Then $\ncl{r_0}{F} = M \ni a^2$ and $\expa(r_0) = 2$ (in particular $r_0 \ne 1$). If $r_0$ involved $t$ or $t^{-1}$, then by Magnus's Freiheitssatz~\cite{Mag30} the canonical homomorphism $\langle a \rangle \to F(a,t)/\ncl{r_0}{F}$ would be injective, contradicting $a^2 \in \ncl{r_0}{F}$. It follows that $r_0 = a^k$ for some $k \in \mathbb{Z}$, and applying $\expa$ yields $k = 2$, so $r = g a^2 g^{-1}$ and $M = \ncl{g a^2 g^{-1}}{F} = N$.

**Proof (Proof of Theorem~(thm:bicyclic)).** 
To prove~(i), we map $F(a,t)$ into the wreath product $(\mathbb{Z}/3\mathbb{Z}) \wr S_3 \le \Sym(\Omega)$ on $\Omega = (\mathbb{Z}/3\mathbb{Z})^2$ so that the three cosets $1, \bar{t}, \overline{at}$ act on distinct fibers while the image of $N$ lies in the abelian base group. Using left composition $(\sigma\tau)(p) = \sigma(\tau(p))$ in $\Sym(\Omega)$, define $\phi \colon F(a,t) \to \Sym(\Omega)$ on the free generators by
\[
  \phi(t)(i,j) = (i+1,\, j), \qquad
  \phi(a)(i,j) = \begin{cases} (0,\, j+1) & \text{if } i = 0, \\ (-i,\, j) & \text{if } i \ne 0. \end{cases}
\]
Let $V = \{(i,j) \mapsto (i,\, j + f(i)) : f \colon \mathbb{Z}/3\mathbb{Z} \to \mathbb{Z}/3\mathbb{Z}\} \cong (\mathbb{Z}/3\mathbb{Z})^3$ be the abelian subgroup of fiberwise shifts, and for $k, c \in \mathbb{Z}/3\mathbb{Z}$ let $\tau_{k,c} \in V$ be the shift $(k,j) \mapsto (k, j+c)$ fixing all fibers $i \ne k$. For any skew-product permutation $\sigma(i,j) = (\pi(i),\, j + s(i))$ with $\pi \in \Sym(\mathbb{Z}/3\mathbb{Z})$ and any $\nu \in V$, direct evaluation yields $(\sigma\nu\sigma^{-1})(i',j') = (i',\, j' + f(\pi^{-1}(i'))) \in V$, and in particular $\sigma \tau_{k,c} \sigma^{-1} = \tau_{\pi(k),c}$. Both $\phi(t)$ (with $\pi_t(i) = i+1$) and $\phi(a)$ (with $\pi_a(i) = -i$) have this form, so $\phi(F)$ normalizes~$V$. Since $\phi(a^2)(0,j) = (0,j+2) = (0,j-1)$ and $\phi(a^2)(i,j) = (i,j)$ for $i \ne 0$, we have $\phi(a^2) = \tau_{0,-1} \in V$. Hence $\phi(N) \le V$, and because $V$ is abelian, $\phi([N,N]) = \{\id_\Omega\}$.

From $\phi(a^2) = \tau_{0,-1}$ we get $\phi(a^4) = \tau_{0,1}$ and $\phi(a^{-4}) = \tau_{0,-1}$. Since $\pi_t(0) = 1$ and $(\pi_a \circ \pi_t)(0) = \pi_a(1) = 2$ in $\mathbb{Z}/3\mathbb{Z}$, applying $\phi$ to~(eq:w-decomp) gives
\[
  \phi(w) = \phi(X_{at}^2)\,\phi(X_1)\,\phi(X_t^{-2}) = \tau_{2,1}\,\tau_{0,-1}\,\tau_{1,-1},
\]
which shifts the three fibers by $-1, -1, +1$ modulo~$3$ and therefore has no fixed points on~$\Omega$. Now suppose $r \in F$ satisfies $r^{-1} w \in [\ncl{r}{F}, \ncl{r}{F}]$ and $G^{(\omega)} = \ncl{q(r)}{G}$. By Lemma~(lem:freiheit), $r = g a^2 g^{-1}$ for some $g \in F$ and $\ncl{r}{F} = N$. Then $\phi(r) = \phi(g)\,\tau_{0,-1}\,\phi(g)^{-1}$ fixes the six points $\phi(g)(\{1,2\} \times \mathbb{Z}/3\mathbb{Z})$, whereas $\phi(w)$ is fixed-point-free. Thus $\phi(r^{-1} w) \ne \id_\Omega$, contradicting $r^{-1} w \in [N,N] \le \ker(\phi)$ and proving~(i).

For~(ii), the length-$14$ word $w$ is cyclically reduced and not a proper power (its two halves $a t a^4 t^{-1}$ and $a t a^{-4} t^{-1}$ of length~$7$ differ, and $a^4$ rules out periods~$1$ and~$2$), so $G$ is torsion-free by the torsion theorem of Karrass, Magnus, and Solitar~\cite{KMS60}. To verify $H \ne 1$, write $b = t a^4 t^{-1}$ so that $w = a b a b^{-1}$, and define $\psi \colon F \to S_8 = \Sym(\{0,\dots,7\})$ by $\psi(a) = (0\;1\;2\;3\;4\;5\;6\;7)$ and $\psi(t) = (4\;7)(5\;6)$. Then $\psi(a^4) = (0\;4)(1\;5)(2\;6)(3\;7)$, so $\psi(b) = \psi(t)\psi(a^4)\psi(t)^{-1} = (0\;7)(1\;6)(2\;5)(3\;4)$ is the reflection $x \mapsto 7 - x \pmod 8$, which inverts the $8$-cycle $\psi(a)$. Hence $\psi(w) = \id$, while $\psi(a^2) = (0\;2\;4\;6)(1\;3\;5\;7) \ne \id$, proving $q(a^2) \ne 1$ and $H \ne 1$.

Finally, since $\ncl{w}{F} \le N$, the projection $F \twoheadrightarrow Q = F/N = \langle \bar{a}, \bar{t} \mid \bar{a}^2 = 1 \rangle \cong C_2 * \mathbb{Z}$ factors through a surjection $\pi \colon G \twoheadrightarrow Q$ with $\ker(\pi) = H$. Let $C_2 = \{0,1\}$ act on $F_2 = F(x,y)$ by exchanging $x$ and~$y$; sending $\bar{a} \mapsto (1,1)$ and $\bar{t} \mapsto (x,0)$ defines an isomorphism $Q \xrightarrow{\sim} F_2 \rtimes C_2$, with inverse $(v,\varepsilon) \mapsto \eta(v)\bar{a}^\varepsilon$ where $\eta(x) = \bar{t}$ and $\eta(y) = \bar{a}\bar{t}\bar{a}$. It follows that $Q^{(1)} \le F_2$ and $Q^{(n+1)} \le F_2^{(n)}$ for all $n \ge 0$. Since free groups are residually nilpotent and in particular residually solvable~\cite{Mag35}, we get $Q^{(\omega)} = 1$. This gives $\pi(G^{(\omega)}) \le Q^{(\omega)} = 1$, so $G^{(\omega)} \le \ker(\pi) = H$. Combined with Lemma~(lem:two-comm) ($H = [H,H] \le G^{(\omega)}$), we conclude that $G^{(\omega+1)} = G^{(\omega)} = H$ and $G/G^{(\omega)} \cong C_2 * \mathbb{Z}$.

## Proof of Theorem~(thm:bg13
)

Throughout this section, let $F = F(a,t)$, $b = t a t^{-1}$, $w_{\BG} = [b,a]a^{-2} = t a t^{-1} a t a^{-1} t^{-1} a^{-3} \in F$, $G = \BG(1,3) = F/\ncl{w_{\BG}}{F} = \langle a,t \mid b a b^{-1} = a^3 \rangle$, $c = b^{-1} a b \in G$, and $g = [[a, t c t^{-1}], a] \in G$.

In every solvable quotient of $\BG(1,3)$, iterating the relation $b a b^{-1} = a^3$ forces the image of~$a$ to have finite order coprime to~$3$, collapsing $c$ into $\langle a \rangle$ and killing~$g$; in $\BG(1,3)$ itself, however, $g$ is Britton-reduced of $t$-length~$8$.

**Lemma.** 
In $G = \BG(1,3)$, we have $g \in G^{(\omega)}$ and $g \ne 1$.

**Proof.** 
Let $\phi \colon G \to K$ be any homomorphism to a solvable group $K$ of derived length~$k$ ($K^{(k)} = 1$), and write $\bar{x} = \phi(x)$. Define $m_0 = 1$ and $m_{j+1} = m_j(3^{m_j} - 1) \ge 1$ for $j \ge 0$. By induction on~$j$, we have $\bar{a}^{m_j} \in K^{(j)}$: the base case $j = 0$ is trivial, and if $\bar{a}^m \in K^{(j)}$, then normality gives $\bar{b}^m = \bar{t}\bar{a}^m\bar{t}^{-1} \in K^{(j)}$, while $\bar{b}\bar{a}\bar{b}^{-1} = \bar{a}^3$ yields $\bar{b}^m \bar{a}^m \bar{b}^{-m} = \bar{a}^{m \cdot 3^m}$ and hence
\[
  [\bar{b}^m, \bar{a}^m] = \bar{a}^{m(3^m - 1)} \in [K^{(j)}, K^{(j)}] = K^{(j+1)}.
\]
Since $K^{(k)} = 1$, we get $\bar{a}^{m_k} = 1$, so $\bar{a}$ has finite order $N_0 \ge 1$ in~$K$. Conjugacy gives $\bar{b}^{N_0} = 1$, whence $\bar{a} = \bar{b}^{N_0} \bar{a} \bar{b}^{-N_0} = \bar{a}^{3^{N_0}}$; thus $N_0 \mid (3^{N_0} - 1)$ and $\gcd(N_0, 3) = 1$. Pick an integer $u \ge 1$ with $3u \equiv 1 \pmod{N_0}$. Since $\bar{c} = \bar{b}^{-1}\bar{a}\bar{b}$ is conjugate to~$\bar{a}$, we have $\bar{c}^{N_0} = 1$, while $\bar{c}^3 = \bar{b}^{-1}\bar{a}^3\bar{b} = \bar{a}$; therefore $\bar{c} = \bar{c}^{3u} = \bar{a}^u$. Conjugating by~$\bar{t}$ gives $\bar{t}\bar{c}\bar{t}^{-1} = \bar{b}^u$, so
\[
  [\bar{a},\, \bar{t}\bar{c}\bar{t}^{-1}] = [\bar{a}, \bar{b}^u] = \bar{a}(\bar{b}^u \bar{a} \bar{b}^{-u})^{-1} = \bar{a}^{1 - 3^u} \in \langle \bar{a} \rangle,
\]
which commutes with $\bar{a}$, giving $\phi(g) = 1$. Applying this to $G \twoheadrightarrow G/G^{(k)}$ for every $k \ge 0$ yields $g \in G^{(\omega)}$.

To see that $g \ne 1$, present $G$ as the HNN extension $\langle \BS(1,3), t \mid t a t^{-1} = b \rangle$, where $\BS(1,3) = \langle a,b \mid b a b^{-1} = a^3 \rangle \cong \mathbb{Z}[1/3] \rtimes \mathbb{Z}$ under $(x_1, k_1)(x_2, k_2) = (x_1 + 3^{k_1} x_2,\, k_1 + k_2)$, with $a = (1,0)$ and $b = (0,1)$. In this model, $\langle a \rangle = \mathbb{Z} \times \{0\}$, $\langle b \rangle = \{0\} \times \mathbb{Z}$, and $c = b^{-1} a b = (1/3, 0) \notin \langle a \rangle$. Expanding $g = [[a, t c t^{-1}], a]$ gives
\[
  g = a\, t\, c\, t^{-1}\, a^{-1}\, t\, c^{-1}\, t^{-1}\, a\, t\, c\, t^{-1}\, a\, t\, c^{-1}\, t^{-1}\, a^{-2}.
\]
Every $t h t^{-1}$ subword has $h = c^{\pm 1} = (\pm 1/3, 0) \notin \langle a \rangle$, and every $t^{-1} h t$ subword has $h = a^{\pm 1} = (\pm 1, 0) \notin \langle b \rangle$. Thus $g$ is Britton-reduced of $t$-length~$8 > 0$, so $g \ne 1$ by Britton's lemma~\cite{Bri63}.

An explicit solvable quotient of $\BG(1,3)$ of order~$24$ already separates all ten prefixes of $w_{\BG}$, enabling Weinbaum's theorem and Fox derivations to lock any candidate witness~$r$ to the conjugacy class of~$w_{\BG}$.

**Proof (Proof of Theorem~(thm:bg13)).** 
Part~(i) is Lemma~(lem:bg13-nonrs). For~(ii), suppose for contradiction that $r \in F(a,t)$ satisfies $r^{-1} w_{\BG} \in [M,M]$ (where $M = \ncl{r}{F}$) and $G^{(\omega)} = \ncl{q(r)}{G}$. Then $w_{\BG} \in M$, so $r \ne 1$, $\ncl{w_{\BG}}{F} \le M$, and $Q = F/M \cong G/G^{(\omega)}$. Write $u \mapsto \bar{u}$ for the projection $F \twoheadrightarrow Q$.

Consider the semidirect product $S = Q_8 \rtimes C_3$ of order~$24$, where the generator $\sigma \in C_3$ acts on the quaternion group $Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$ by $i \mapsto j \mapsto k \mapsto i$, with group law $(x_1, \sigma^{d_1})(x_2, \sigma^{d_2}) = (x_1 \sigma^{d_1}(x_2),\, \sigma^{d_1+d_2})$. The series $S \triangleright Q_8 \triangleright \{\pm 1\} \triangleright \{1\}$ has abelian factors, so $S^{(3)} = 1$. Defining $\psi \colon F \to S$ by $\psi(a) = (i,1)$ and $\psi(t) = (1,\sigma)$ sends $b = t a t^{-1} \mapsto (j,1)$ and satisfies $\psi(bab^{-1}) = (j i j^{-1}, 1) = (-i,1) = \psi(a^3)$, so $\psi$ factors through $G$, hence through $G/G^{(3)}$, and therefore through $Q = G/G^{(\omega)}$. Evaluating $\psi$ on the ten prefixes $p_0, \dots, p_9$ of $w_{\BG} = t a t^{-1} a t a^{-1} t^{-1} a^{-3}$ produces
\[
  (1,1),\; (1,\sigma),\; (j,\sigma),\; (j,1),\; (-k,1),\; (-k,\sigma),\; (-i,\sigma),\; (-i,1),\; (-1,1),\; (i,1) \in S,
\]
which are pairwise distinct; hence $\bar{p}_0, \dots, \bar{p}_9$ are pairwise distinct in~$Q$.

Let $E = \mathbb{Z}[Q] e_a \oplus \mathbb{Z}[Q] e_t$ be the free left $\mathbb{Z}[Q]$-module on $\{e_a, e_t\}$, with $\mathbb{Z}$-basis $\{v e_s : v \in Q,\, s \in \{a,t\}\}$, and let $\delta_Q \colon F \to E$ be the Fox derivation~\cite{Fox53} determined by $\delta_Q(s) = e_s$ ($s \in \{a,t\}$) and $\delta_Q(uv) = \delta_Q(u) + \bar{u}\,\delta_Q(v)$. Explicitly, for any word $u = s_0^{\varepsilon_0} \cdots s_{L-1}^{\varepsilon_{L-1}} \in F$ ($s_m \in \{a,t\}$, $\varepsilon_m \in \{\pm 1\}$) with prefixes $q_0 = 1$ and $q_{m+1} = q_m \overline{s_m}^{\varepsilon_m} \in Q$,
\[
  \delta_Q(u) = \sum_{m=0}^{L-1} \varepsilon_m \tilde{q}_m e_{s_m}, \qquad
  \tilde{q}_m = \begin{cases} q_m & \text{if } \varepsilon_m = +1, \\ q_{m+1} & \text{if } \varepsilon_m = -1. \end{cases}
\]
On~$M$, we have $\bar{u} = 1$, so $\delta_Q|_M \colon M \to E$ is a homomorphism into an abelian group, whence $\delta_Q([M,M]) = 0$; moreover, $0 = \delta_Q(h h^{-1}) = \delta_Q(h) + \bar{h}\,\delta_Q(h^{-1})$ gives $\delta_Q(h u h^{-1}) = \bar{h}\,\delta_Q(u)$ for all $h \in F$ and $u \in M$.

Observe that if $u = s_0^{\varepsilon_0} \cdots s_{L-1}^{\varepsilon_{L-1}} \in M$ ($L \ge 1$) is freely and cyclically reduced and its prefixes $q_0, \dots, q_{L-1}$ are pairwise distinct in~$Q$, then the $L$ basis elements $\tilde{q}_m e_{s_m}$ ($0 \le m < L$) are pairwise distinct. Indeed, suppose $\tilde{q}_m e_{s_m} = \tilde{q}_{m'} e_{s_{m'}}$ with $0 \le m < m' < L$, so $s_m = s_{m'}$ and $\tilde{q}_m = \tilde{q}_{m'}$ (with $q_L = \bar{u} = 1 = q_0$). Distinctness of $q_0, \dots, q_{L-1}$ immediately rules out $\varepsilon_m = \varepsilon_{m'} = +1$ ($q_m = q_{m'}$) and $\varepsilon_m = \varepsilon_{m'} = -1$ ($q_{m+1} = q_{m'+1}$); if $\varepsilon_m = +1$ and $\varepsilon_{m'} = -1$, then $q_m = q_{m'+1}$ forces $m = 0$ and $m' = L - 1$, contradicting cyclic reduction of~$u$; if $\varepsilon_m = -1$ and $\varepsilon_{m'} = +1$, then $q_{m+1} = q_{m'}$ forces $m' = m + 1$, contradicting free reduction of~$u$.

Let $r_0 = h r h^{-1}$ ($h \in F$) be a cyclically reduced conjugate of~$r$, of length $L \ge 1$, so $\ncl{r_0}{F} = M$. By Weinbaum's theorem~\cite{Wei72} (see also~\cite[Theorem~3.1]{Lin26}), every proper non-empty subword of~$r_0$ is non-trivial in $Q = F/\ncl{r_0}{F}$ (if $r_0 = u^k$ with $k \ge 2$ and $u$ not a proper power, any proper non-empty subword of~$r_0$ either equals $(u')^j$ for a cyclic permutation $u'$ of~$u$ and some $1 \le j < k$, and so is non-trivial in~$Q$ by~\cite{KMS60}, or projects to a proper non-empty subword of~$u$ in $F/\ncl{u}{F}$, and so is non-trivial by~\cite{Wei72}). The $L$ prefixes $q_0, \dots, q_{L-1}$ of $r_0$ are then pairwise distinct in~$Q$. By the observation above, neither $\delta_Q(r_0)$ nor $\bar{h}\,\delta_Q(w_{\BG})$ has any cancellation in the $\mathbb{Z}$-basis $\{v e_s\}$ of~$E$.

Since $r^{-1} w_{\BG} \in [M,M]$, we have $\delta_Q(r) = \delta_Q(w_{\BG})$ and thus $\delta_Q(r_0) = \bar{h}\,\delta_Q(w_{\BG})$. Comparing supports and signs in $\{v e_s\}$ forces $L = 10$ and equality of the two sets of ten signed basis elements:
\[
  \{\varepsilon_m \tilde{q}_m e_{s_m} : m \in \mathbb{Z}/10\mathbb{Z}\}
  = \{\eta_n (\bar{h} \tilde{p}_n) e_{y_n} : n \in \mathbb{Z}/10\mathbb{Z}\},
\]
where $w_{\BG} = y_0^{\eta_0} \cdots y_9^{\eta_9}$ and $\tilde{p}_n$ equals $\bar{p}_n$ if $\eta_n = +1$ and $\bar{p}_{n+1}$ if $\eta_n = -1$. Each signed basis element $\varepsilon v e_s$ uniquely determines its starting vertex ($v$ if $\varepsilon = +1$, $v\bar{s}$ if $\varepsilon = -1$), its ending vertex ($v\bar{s}$ if $\varepsilon = +1$, $v$ if $\varepsilon = -1$), and its signed letter $s^\varepsilon$. Because the ten starting vertices $\bar{h}\bar{p}_0, \dots, \bar{h}\bar{p}_9$ of the right-hand set are pairwise distinct in~$Q$, each occurs exactly once. Since $q_0 = 1$ starts $\varepsilon_0 \tilde{q}_0 e_{s_0}$, we have $1 = \bar{h}\bar{p}_j$ for a unique $j \in \mathbb{Z}/10\mathbb{Z}$, and following the unique element starting at $q_m = \bar{h}\bar{p}_{j+m}$ inductively for $m = 0, \dots, 9$ forces $s_m^{\varepsilon_m} = y_{j+m}^{\eta_{j+m}}$ and $q_{m+1} = \bar{h}\bar{p}_{j+m+1}$ in $\mathbb{Z}/10\mathbb{Z}$. Hence $r_0$ is a cyclic permutation of $w_{\BG}$, so $r$ is conjugate to $w_{\BG}$ in~$F$. This gives $G^{(\omega)} = \ncl{q(r)}{G} = \ncl{q(w_{\BG})}{G} = 1$, contradicting Lemma~(lem:bg13-nonrs).

## Verification and Acknowledgments

The language model Gemini 4 Neon did the heavy lifting on both the proof and the prose; the author claims no mastery of the subject. A computer-checked Lean proof of the main result is archived at <https://doi.org/10.5281/zenodo.24968896>. The formalization is independently verified and registered in the Palomar Registry (`PALOMAR-2026-12-18-000081`, <https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000081&version=1>).

## References

- **[Bau71]** G.~Baumslag,
*Positive one-relator groups*,
Trans.\ Amer.\ Math.\ Soc.\ **156** (1971), 165--183.

- **[Bri63]** J.~L.~Britton,
*The word problem*,
Ann.\ of Math.\ (2) **77** (1963), 16--32.

- **[BH72]** R.~G.~Burns and V.~W.~D.~Hale,
*A note on group rings of certain torsion-free groups*,
Canad.\ Math.\ Bull.\ **15** (1972), 441--445.

- **[Fox53]** R.~H.~Fox,
*Free differential calculus. I. Derivation in the free group ring*,
Ann.\ of Math.\ (2) **57** (1953), 547--560.

- **[Hig40]** G.~Higman,
*The units of group-rings*,
Proc.\ London Math.\ Soc.\ (2) **46** (1940), 231--248.

- **[KMS60]** A.~Karrass, W.~Magnus, and D.~Solitar,
*Elements of finite order in groups with a single defining relation*,
Comm.\ Pure Appl.\ Math.\ **13** (1960), 57--66.

- **[KHOO26]** L.~Koch-Hyde, S.~O'Connor, and \'E.~Olive,
*More residually solvable one-relator groups*,
preprint, 2026, `arXiv:2606.13933`.

- **[Lin26]** M.~Linton,
*Residually rationally solvable one-relator groups*,
Bull.\ Lond.\ Math.\ Soc.\ **58** (2026), no.~1, e70210,
<https://doi.org/10.1112/blms.70210> (`arXiv:2407.09272`).

- **[LNB25]** M.~Linton and C.-F.~Nyberg-Brodda,
*The theory of one-relator groups: history and recent progress*,
preprint, 2025, `arXiv:2501.18306`.

- **[Lyn50]** R.~C.~Lyndon,
*Cohomology theory of groups with a single defining relation*,
Ann.\ of Math.\ (2) **52** (1950), 650--665.

- **[Mag30]** W.~Magnus,
*\"Uber diskontinuierliche Gruppen mit einer definierenden Relation (Der Freiheitssatz)*,
J.\ Reine Angew.\ Math.\ **163** (1930), 141--165.

- **[Mag35]** W.~Magnus,
*Beziehungen zwischen Gruppen und Idealen in einem speziellen Ring*,
Math.\ Ann.\ **111** (1935), 259--280.

- **[RS91]** J.~Ritter and S.~K.~Sehgal,
*Construction of units in integral group rings of finite nilpotent groups*,
Trans.\ Amer.\ Math.\ Soc.\ **324** (1991), no.~2, 603--621.

- **[Str74]** R.~Strebel,
*Homological methods applied to the derived series of groups*,
Comment.\ Math.\ Helv.\ **49** (1974), 302--332.

- **[Wei72]** C.~M.~Weinbaum,
*On relators and diagrams for groups with one defining relation*,
Illinois J.\ Math.\ **16** (1972), 308--322.
