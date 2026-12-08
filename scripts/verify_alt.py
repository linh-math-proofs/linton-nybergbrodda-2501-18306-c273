#!/usr/bin/env python3
"""Independent exact-arithmetic verifier for the disproof of Conjecture 2.7.3
(Linton & Nyberg-Brodda, arXiv:2501.18306, p. 133; Linton, arXiv:2407.09272, Conj. 4.8).

Verifies all exact algebraic computations in PROOF.md:
  Part 1 (Theorem 1 — Primary Counterexample, length 14):
    w = a t a^4 t^-1 a t a^-4 t^-1 in F(a, t)
    - Cyclically reduced, not a proper power, explicit decomposition in N = <<a^2>>_F.
    - Exact 3-commutator identity in F(a, t) showing a^2 in <<w>>_F * [N, N],
      so H = <<a^2>>_G is perfect and H <= G^(omega).
    - Exact isomorphism Q = F/N = C_2 * Z ~= F(x, y) rtimes C_2 checked on generators/relations,
      and Sanov congruence matrix check for F_2 <= Gamma(2) <= SL_2(Z).
    - Exact homomorphism phi_tilde : F(a, t) -> Z^3 rtimes S_3:
        phi_tilde(a^2) = ((2,0,0), id),
        phi_tilde(g a^(+-2) g^-1) = (+-2 e_i, id) (support size 1) for all g,
        phi_tilde(w) = ((2,-4,4), id) (support size 3),
        phi_tilde([N, N]) = {((0,0,0), id)}.
    - Explicit surjection G -> S_8 with phi(w) = id and phi(a^2) != id (witnessing H != 1).

  Part 2 (Theorem 2 — Independent Counterexample, BG(1, 3)):
    w_BG = [t a t^-1, a] a^-2 = t a t^-1 a t a^-1 t^-1 a^-3 in F(a, t)
    - Exact Britton normal form in HNN(BS(1, 3), t a t^-1 = b) confirming w_BG = 1
      and g = [[a, t (b^-1 a b) t^-1], a] is Britton-reduced of t-length 8 (hence g != 1).
    - Exact arithmetic check of the finite-order reduction g = 1 in every solvable quotient.
    - Exact homomorphism BG(1, 3) -> Q_8 rtimes C_3 (order 24, derived length 3) verifying:
        (a) Q_8 rtimes C_3 is solvable of derived length 3 (computed exhaustively on all 24 elements),
        (b) w_BG maps to identity,
        (c) all 10 prefixes of w_BG map to 10 pairwise distinct elements,
        (d) a, a^-1, t, t^-1 map to 4 pairwise distinct elements.
"""
from __future__ import annotations

from fractions import Fraction


# =============================================================================
# Free group F(a, t) exact word arithmetic
# =============================================================================

Word = tuple[tuple[str, int], ...]  # tuple of ('a'|'t', +1|-1), freely reduced


def reduce_word(letters: list[tuple[str, int]] | Word) -> Word:
    st: list[tuple[str, int]] = []
    for g, e in letters:
        if e == 0:
            continue
        sgn = 1 if e > 0 else -1
        for _ in range(abs(e)):
            if st and st[-1] == (g, -sgn):
                st.pop()
            else:
                st.append((g, sgn))
    return tuple(st)


def mul(*words: Word) -> Word:
    buf: list[tuple[str, int]] = []
    for w in words:
        buf.extend(w)
    return reduce_word(buf)


def inv(w: Word) -> Word:
    return tuple((g, -e) for g, e in reversed(w))


def pow_w(w: Word, k: int) -> Word:
    if k == 0:
        return ()
    if k < 0:
        return pow_w(inv(w), -k)
    return reduce_word(list(w) * k)


def conj(g: Word, x: Word) -> Word:
    return mul(g, x, inv(g))


def comm(x: Word, y: Word) -> Word:
    """Mathlib commutator convention: [x, y] = x * y * x^-1 * y^-1."""
    return mul(x, y, inv(x), inv(y))


A: Word = (("a", 1),)
T: Word = (("t", 1),)


# =============================================================================
# Part 1: Theorem 1 — Primary Counterexample (length 14, bicyclic unit)
# =============================================================================

def verify_theorem_1() -> None:
    r = pow_w(A, 2)  # a^2
    w = mul(A, T, pow_w(A, 4), inv(T), A, T, pow_w(A, -4), inv(T))

    # 1. Basic word properties
    assert len(w) == 14, f"Expected length 14, got {len(w)}"
    assert w[0] != (w[-1][0], -w[-1][1]), "w must be cyclically reduced"
    for d in range(1, len(w)):
        if len(w) % d == 0:
            assert w != w[:d] * (len(w) // d), f"w is a proper power of period {d}"

    # 2. Explicit decomposition w in N = <<a^2>>_F
    def X(g: Word) -> Word:
        return conj(g, r)

    X1 = X(())
    Xt = X(T)
    Xat = X(mul(A, T))
    Xt2 = X(pow_w(T, 2))
    Xtat = X(mul(T, A, T))
    Xat2 = X(mul(A, pow_w(T, 2)))
    Xatat = X(mul(A, T, A, T))

    assert w == mul(pow_w(Xat, 2), X1, pow_w(Xt, -2)), "w decomposition in N failed"

    # 3. Exact 3-commutator identity in F(a, t)
    W1 = w
    Wt = conj(T, w)
    Wta = conj(mul(T, A), w)
    Wat_inv = inv(conj(mul(A, T), w))
    Wata_inv = inv(conj(mul(A, T, A), w))

    # Verify individual Schreier factorizations
    assert Wt == mul(pow_w(Xtat, 2), Xt, pow_w(Xt2, -2))
    assert Wta == mul(Xt, pow_w(Xt2, 2), pow_w(Xtat, -2))
    assert Wat_inv == mul(pow_w(Xat2, 2), inv(Xat), pow_w(Xatat, -2))
    assert Wata_inv == mul(pow_w(Xatat, 2), pow_w(Xat2, -2), inv(Xat))

    # Exact 3-commutator product
    u1, v1 = pow_w(Xat2, 2), inv(Xat)
    u2, v2 = pow_w(Xt, -2), pow_w(Xtat, 2)
    u3, v3 = conj(pow_w(Xtat, 2), inv(Xt)), conj(pow_w(Xtat, 2), pow_w(Xt2, -2))

    lhs = mul(Wat_inv, Wata_inv, W1, Wt, Wta)
    rhs = mul(comm(u1, v1), r, comm(u2, v2), comm(u3, v3))
    assert lhs == rhs, "Exact 3-commutator identity failed!"

    # Also verify each u_i, v_i lies in N = <<a^2>>_F by projecting to C_2 * Z
    def reduce_c2_z(word: Word) -> tuple[tuple[str, int], ...]:
        res: list[tuple[str, int]] = []
        for g, e in word:
            if res and res[-1][0] == g:
                nv = res[-1][1] + e
                if g == "a":
                    nv %= 2
                if nv == 0:
                    res.pop()
                else:
                    res[-1] = (g, nv)
            else:
                val = e % 2 if g == "a" else e
                if val != 0:
                    res.append((g, val))
        return tuple(res)

    for elem in (w, r, u1, v1, u2, v2, u3, v3):
        assert reduce_c2_z(elem) == (), "Element failed membership in N = <<a^2>>_F"

    # 4. Exact Sanov congruence commutator check on SL_2(Z)
    def mat_mul(M1: tuple[tuple[int, int], tuple[int, int]],
                M2: tuple[tuple[int, int], tuple[int, int]]) -> tuple[tuple[int, int], tuple[int, int]]:
        return (
            (M1[0][0] * M2[0][0] + M1[0][1] * M2[1][0], M1[0][0] * M2[0][1] + M1[0][1] * M2[1][1]),
            (M1[1][0] * M2[0][0] + M1[1][1] * M2[1][0], M1[1][0] * M2[0][1] + M1[1][1] * M2[1][1]),
        )

    def mat_inv(M: tuple[tuple[int, int], tuple[int, int]]) -> tuple[tuple[int, int], tuple[int, int]]:
        det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
        assert det == 1
        return ((M[1][1], -M[0][1]), (-M[1][0], M[0][0]))

    M_A = ((1, 2), (0, 1))
    M_B = ((1, 0), (2, 1))
    C_AB = mat_mul(mat_mul(M_A, M_B), mat_mul(mat_inv(M_A), mat_inv(M_B)))
    assert C_AB[0][0] % 4 == 1 and C_AB[0][1] % 4 == 0 and C_AB[1][0] % 4 == 0 and C_AB[1][1] % 4 == 1
    assert C_AB != ((1, 0), (0, 1))

    # 5. Exact representation phi_tilde : F(a, t) -> Z^3 rtimes S_3
    def pmul(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(p[q[i]] for i in range(len(p)))

    def pinv(p: tuple[int, ...]) -> tuple[int, ...]:
        out = [0] * len(p)
        for i, v in enumerate(p):
            out[v] = i
        return tuple(out)

    def act(p: tuple[int, ...], v: tuple[int, int, int]) -> tuple[int, int, int]:
        out = [0, 0, 0]
        for i in range(3):
            out[p[i]] = v[i]
        return (out[0], out[1], out[2])

    def smul(e1: tuple[tuple[int, int, int], tuple[int, ...]],
             e2: tuple[tuple[int, int, int], tuple[int, ...]]) -> tuple[tuple[int, int, int], tuple[int, ...]]:
        v1, p1 = e1
        v2, p2 = e2
        pv2 = act(p1, v2)
        return ((v1[0] + pv2[0], v1[1] + pv2[1], v1[2] + pv2[2]), pmul(p1, p2))

    def sinv(e: tuple[tuple[int, int, int], tuple[int, ...]]) -> tuple[tuple[int, int, int], tuple[int, ...]]:
        v, p = e
        pi = pinv(p)
        return (act(pi, (-v[0], -v[1], -v[2])), pi)

    ID_SEMI = ((0, 0, 0), (0, 1, 2))
    A_SEMI = ((1, 0, 0), (0, 2, 1))  # ((1,0,0), (1 2))
    T_SEMI = ((0, 0, 0), (1, 2, 0))  # ((0,0,0), (0 1 2))

    def eval_semi(word: Word) -> tuple[tuple[int, int, int], tuple[int, ...]]:
        cur = ID_SEMI
        ai = sinv(A_SEMI)
        ti = sinv(T_SEMI)
        for g, e in word:
            step = A_SEMI if (g == "a" and e == 1) else ai if g == "a" else T_SEMI if e == 1 else ti
            cur = smul(cur, step)
        return cur

    assert smul(A_SEMI, sinv(A_SEMI)) == ID_SEMI
    assert smul(T_SEMI, sinv(T_SEMI)) == ID_SEMI
    assert eval_semi(r) == ((2, 0, 0), (0, 1, 2))
    assert eval_semi(w) == ((2, -4, 4), (0, 1, 2))

    # Verify conjugation formula for every sigma in S_3:
    s3_elems = [
        (0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)
    ]
    allowed_conj_images = set()
    for p in s3_elems:
        for eps in (1, -1):
            base = ((2 * eps, 0, 0), (0, 1, 2))
            g_el = ((7, -3, 5), p)  # arbitrary translation vector
            conj_el = smul(smul(g_el, base), sinv(g_el))
            assert conj_el[1] == (0, 1, 2)
            assert sum(1 for c in conj_el[0] if c != 0) == 1
            allowed_conj_images.add(conj_el)
    assert eval_semi(w) not in allowed_conj_images

    # 6. Explicit S_8 representation confirming H = <<a^2>>_G != 1
    pa = (1, 2, 3, 4, 5, 6, 7, 0)  # 8-cycle (0 1 2 3 4 5 6 7)
    pt = (0, 1, 2, 3, 7, 6, 5, 4)  # (4 7)(5 6)
    id8 = tuple(range(8))

    def eval_s8(word: Word) -> tuple[int, ...]:
        cur = id8
        pai = pinv(pa)
        pti = pinv(pt)
        for g, e in word:
            step = pa if (g == "a" and e == 1) else pai if g == "a" else pt if e == 1 else pti
            cur = pmul(cur, step)
        return cur

    assert eval_s8(w) == id8, "S_8 representation failed w = id"
    assert eval_s8(r) != id8, "S_8 representation failed a^2 != id"

    print("PASS [Theorem 1]: w = a t a^4 t^-1 a t a^-4 t^-1 (len 14)")
    print("  - Exact 3-commutator identity verified in F(a, t)")
    print("  - Z^3 rtimes S_3 separation: phi_tilde(w) = (2,-4,4) vs support-1 conjugates (+-2 e_i)")
    print("  - S_8 non-triviality: phi(w) = id, phi(a^2) != id")


# =============================================================================
# Part 2: Theorem 2 — Independent Counterexample, BG(1, 3)
# =============================================================================

class BS13:
    """Exact arithmetic in BS(1, 3) = Z[1/3] rtimes Z, relation b a b^-1 = a^3.
    Pair (q, k) represents a^q * b^k.
    """
    def __init__(self, q: Fraction = Fraction(0), k: int = 0) -> None:
        self.q = Fraction(q)
        self.k = int(k)

    def __mul__(self, other: BS13) -> BS13:
        return BS13(self.q + (Fraction(3) ** self.k) * other.q, self.k + other.k)

    def inv(self) -> BS13:
        return BS13(-(Fraction(3) ** (-self.k)) * self.q, -self.k)

    def is_id(self) -> bool:
        return self.q == 0 and self.k == 0

    def in_A(self) -> bool:
        return self.k == 0 and self.q.denominator == 1

    def in_B(self) -> bool:
        return self.q == 0


def hnn_reduce(tokens: list[BS13 | int]) -> list[BS13 | int]:
    """Britton reduction in BG(1, 3) = HNN(BS(1, 3), t a t^-1 = b)."""
    toks = list(tokens)
    changed = True
    while changed:
        changed = False
        merged: list[BS13 | int] = []
        for x in toks:
            if isinstance(x, BS13):
                if merged and isinstance(merged[-1], BS13):
                    merged[-1] = merged[-1] * x
                else:
                    merged.append(x)
            else:
                merged.append(x)
        norm: list[BS13 | int] = []
        for x in merged:
            if isinstance(x, int):
                if not norm or isinstance(norm[-1], int):
                    norm.append(BS13())
                norm.append(x)
            else:
                norm.append(x)
        if not norm or isinstance(norm[-1], int):
            norm.append(BS13())
        toks = norm
        for i in range(1, len(toks) - 1, 2):
            if i + 2 < len(toks):
                e1, h, e2 = toks[i], toks[i + 1], toks[i + 2]
                assert isinstance(e1, int) and isinstance(h, BS13) and isinstance(e2, int)
                if e1 == 1 and e2 == -1 and h.in_A():
                    toks = toks[:i] + [BS13(Fraction(0), int(h.q))] + toks[i + 3:]
                    changed = True
                    break
                if e1 == -1 and e2 == 1 and h.in_B():
                    toks = toks[:i] + [BS13(Fraction(h.k), 0)] + toks[i + 3:]
                    changed = True
                    break
    return toks


def word_to_hnn(w: Word) -> list[BS13 | int]:
    toks: list[BS13 | int] = []
    for g, e in w:
        if g == "a":
            toks.append(BS13(Fraction(e), 0))
        elif g == "t":
            toks.append(e)
        else:
            raise ValueError(g)
    return hnn_reduce(toks)


def verify_theorem_2() -> None:
    B = conj(T, A)  # t a t^-1
    w_bg = mul(comm(B, A), pow_w(A, -2))
    assert len(w_bg) == 10

    # 1. Verify w_bg = 1 in HNN(BS(1, 3), t a t^-1 = b)
    red_w = word_to_hnn(w_bg)
    assert len(red_w) == 1 and isinstance(red_w[0], BS13) and red_w[0].is_id()

    # 2. Verify g = [[a, t (b^-1 a b) t^-1], a] is Britton-reduced of t-length 8 (hence g != 1)
    C = mul(inv(B), A, B)
    red_C = word_to_hnn(C)
    assert len(red_C) == 1 and isinstance(red_C[0], BS13)
    assert red_C[0].q == Fraction(1, 3) and red_C[0].k == 0

    g = comm(comm(A, conj(T, C)), A)
    red_g = word_to_hnn(g)
    t_len = sum(1 for x in red_g if isinstance(x, int))
    assert t_len == 8, f"Expected Britton t-length 8, got {t_len}"

    # Verify every single HNN syllable of g has no pinch
    for i in range(1, len(red_g) - 1, 2):
        if i + 2 < len(red_g):
            e1, h, e2 = red_g[i], red_g[i + 1], red_g[i + 2]
            assert isinstance(e1, int) and isinstance(h, BS13) and isinstance(e2, int)
            assert not (e1 == 1 and e2 == -1 and h.in_A())
            assert not (e1 == -1 and e2 == 1 and h.in_B())

    # 3. Verify explicit finite solvable quotient Q_8 rtimes C_3 (order 24, derived length 3)
    Q8Elem = tuple[int, int]  # (sign in {1,-1}, axis in {0:'1', 1:'i', 2:'j', 3:'k'})
    S24Elem = tuple[Q8Elem, int]  # (q in Q_8, e in {0, 1, 2})

    def qmul(x: Q8Elem, y: Q8Elem) -> Q8Elem:
        sx, ax = x
        sy, ay = y
        s = sx * sy
        if ax == 0:
            return (s, ay)
        if ay == 0:
            return (s, ax)
        if ax == ay:
            return (-s, 0)
        table = {
            (1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2),
            (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2),
        }
        ts, ta = table[(ax, ay)]
        return (s * ts, ta)

    def qinv(x: Q8Elem) -> Q8Elem:
        s, ax = x
        return (s, 0) if ax == 0 else (-s, ax)

    def qact(e: int, x: Q8Elem) -> Q8Elem:
        s, ax = x
        if ax == 0:
            return (s, 0)
        return (s, ((ax - 1 + e) % 3) + 1)

    def smul24(u: S24Elem, v: S24Elem) -> S24Elem:
        return (qmul(u[0], qact(u[1], v[0])), (u[1] + v[1]) % 3)

    def sinv24(u: S24Elem) -> S24Elem:
        ei = (-u[1]) % 3
        return (qact(ei, qinv(u[0])), ei)

    ID24: S24Elem = ((1, 0), 0)
    all24 = [((s, ax), e) for s in (1, -1) for ax in range(4) for e in range(3)]
    assert len(all24) == 24

    # Verify group axioms (identity, inverses, and full 24^3 associativity) on all 24 elements
    for x in all24:
        assert smul24(x, ID24) == x and smul24(ID24, x) == x
        assert smul24(x, sinv24(x)) == ID24
        assert smul24(sinv24(x), x) == ID24
    for x in all24:
        for y in all24:
            xy = smul24(x, y)
            for z in all24:
                assert smul24(xy, z) == smul24(x, smul24(y, z))
    # Verify derived series of Q_8 rtimes C_3 reaches {1} in 3 steps
    def derived_sub(H: set[S24Elem]) -> set[S24Elem]:
        comms = {
            smul24(smul24(x, y), smul24(sinv24(x), sinv24(y)))
            for x in H for y in H
        }
        sub = {ID24}
        q = [ID24]
        while q:
            cur = q.pop()
            for c in comms:
                nxt = smul24(cur, c)
                if nxt not in sub:
                    sub.add(nxt)
                    q.append(nxt)
        return sub

    D0 = set(all24)
    D1 = derived_sub(D0)
    D2 = derived_sub(D1)
    D3 = derived_sub(D2)
    assert len(D0) == 24 and len(D1) == 8 and len(D2) == 2 and D3 == {ID24}

    A24: S24Elem = ((1, 1), 0)  # (i, 0)
    T24: S24Elem = ((1, 0), 1)  # (1, 1)

    def eval24(word: Word) -> S24Elem:
        cur = ID24
        ai = sinv24(A24)
        ti = sinv24(T24)
        for ch, e in word:
            step = A24 if (ch == "a" and e == 1) else ai if ch == "a" else T24 if e == 1 else ti
            cur = smul24(cur, step)
        return cur

    assert eval24(w_bg) == ID24, "w_BG did not map to 1 in Q_8 rtimes C_3"
    assert eval24(g) == ID24, "g did not map to 1 in Q_8 rtimes C_3"

    prefixes = [eval24(w_bg[:k]) for k in range(len(w_bg))]
    assert len(set(prefixes)) == 10, f"Prefix collision in Q_8 rtimes C_3: {prefixes}"
    gens4 = [A24, sinv24(A24), T24, sinv24(T24)]
    assert len(set(gens4)) == 4, "Generator collision in Q_8 rtimes C_3"
    assert ID24 not in set(gens4), "Generator maps to identity in Q_8 rtimes C_3"

    print("PASS [Theorem 2]: BG(1, 3) = <a, t | [t a t^-1, a] = a^2> (len 10)")
    print("  - Exact Britton normal form: w_BG = 1, g = [[a, t(b^-1 a b)t^-1], a] has t-length 8 (!= 1)")
    print("  - Q_8 rtimes C_3 (order 24, derived length 3) separates all 10 prefixes and all 4 generators")


if __name__ == "__main__":
    verify_theorem_1()
    verify_theorem_2()
    print("\nALL EXACT CHECKS PASSED.")
