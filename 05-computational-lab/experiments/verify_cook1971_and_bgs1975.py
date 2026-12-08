#!/usr/bin/env python3
"""
Computational Verification Suite for Phase 1, Step 1:
  - Cook (1971): Coupled CNF Computation Tableau (Theorem 1),
                 Refutation of Naive Uncoupled F & G & H,
                 Tseitin 3-CNF Splitting,
                 DNF -> D_3 Splitting & Explicit Rigid Gadgets H_i (Theorem 2).
  - Baker, Gill & Solovay (1975): Finite-stage verification of Theorem 3 (P^B != NP^B)
                                  and Theorem 7 (P^F != NP^F cap coNP^F, NP^F != coNP^F).

Zero external dependencies (Python 3.12 stdlib only).
"""

from __future__ import annotations

import itertools
import random
from dataclasses import dataclass
from typing import Callable, Dict, Iterable, List, Optional, Sequence, Set, Tuple


# =============================================================================
# 1. Exact DPLL SAT Solver (Pure Python)
# =============================================================================

Clause = Tuple[int, ...]
CNF = List[Clause]


def dpll_solve(
    cnf: CNF, num_vars: int, priority_max_var: Optional[int] = None
) -> Optional[Dict[int, bool]]:
    """Exact iterative DPLL SAT solver with unit propagation."""

    def simplify_and_propagate(
        clauses: List[List[int]], assign: Dict[int, bool]
    ) -> Optional[Tuple[List[List[int]], Dict[int, bool]]]:
        assign = dict(assign)
        changed = True
        while changed:
            changed = False
            new_clauses: List[List[int]] = []
            for cl in clauses:
                sat = False
                rem: List[int] = []
                for lit in cl:
                    v = abs(lit)
                    if v in assign:
                        val = assign[v] if lit > 0 else not assign[v]
                        if val:
                            sat = True
                            break
                    else:
                        rem.append(lit)
                if sat:
                    continue
                if not rem:
                    return None
                if len(rem) == 1:
                    u = rem[0]
                    v = abs(u)
                    val = u > 0
                    if v in assign and assign[v] != val:
                        return None
                    if v not in assign:
                        assign[v] = val
                        changed = True
                else:
                    new_clauses.append(rem)
            clauses = new_clauses
            if not changed and clauses:
                # Pure-literal elimination (exact, soundness-preserving):
                # collapses unconstrained Tseitin chains immediately!
                pos: Set[int] = set()
                neg: Set[int] = set()
                for cl in clauses:
                    for lit in cl:
                        if lit > 0:
                            pos.add(lit)
                        else:
                            neg.add(-lit)
                pure_pos = pos - neg
                pure_neg = neg - pos
                if pure_pos or pure_neg:
                    for v in pure_pos:
                        assign[v] = True
                    for v in pure_neg:
                        assign[v] = False
                    changed = True
        return clauses, assign

    stack: List[Tuple[List[List[int]], Dict[int, bool]]] = [([list(c) for c in cnf], {})]
    while stack:
        clauses, assign = stack.pop()
        res = simplify_and_propagate(clauses, assign)
        if res is None:
            continue
        clauses, assign = res
        if not clauses:
            for v in range(1, num_vars + 1):
                assign.setdefault(v, False)
            return assign
        # Prefer branching on a base (non-Tseitin) variable appearing in a shortest clause
        chosen_var: Optional[int] = None
        if priority_max_var is not None:
            best_len = 10**9
            for cl in clauses:
                if len(cl) < best_len:
                    for lit in cl:
                        v = abs(lit)
                        if v <= priority_max_var:
                            chosen_var = v
                            best_len = len(cl)
                            break
                    if best_len == 2:
                        break
        if chosen_var is None:
            shortest = min(clauses, key=len)
            chosen_var = min(abs(l) for l in shortest)
        a_false = dict(assign)
        a_false[chosen_var] = False
        a_true = dict(assign)
        a_true[chosen_var] = True
        stack.append((clauses, a_false))
        stack.append((clauses, a_true))
    return None


def verify_cnf_assignment(cnf: CNF, assign: Dict[int, bool]) -> bool:
    for cl in cnf:
        if not any((assign[abs(l)] if l > 0 else not assign[abs(l)]) for l in cl):
            return False
    return True


def tseitin_to_3cnf(cnf: CNF, num_vars: int) -> Tuple[CNF, int]:
    """Convert arbitrary CNF to equisatisfiable 3-CNF (all clauses len <= 3)."""
    out: CNF = []
    next_var = num_vars + 1
    for cl in cnf:
        lits = list(cl)
        if len(lits) <= 3:
            out.append(tuple(lits))
        else:
            # (l1 v l2 v z1) & (~z1 v l3 v z2) & ... & (~z_{m-3} v l_{m-1} v l_m)
            prev_z = next_var
            next_var += 1
            out.append((lits[0], lits[1], prev_z))
            for k in range(2, len(lits) - 2):
                new_z = next_var
                next_var += 1
                out.append((-prev_z, lits[k], new_z))
                prev_z = new_z
            out.append((-prev_z, lits[-2], lits[-1]))
    return out, next_var - 1


# =============================================================================
# 2. Cook (1971) Theorem 1: Single-Tape NTM -> Coupled CNF vs Naive Uncoupled
# =============================================================================

@dataclass(frozen=True)
class SingleTapeNTM:
    states: Tuple[str, ...]        # states[0] = start, states[-1] = accept
    alphabet: Tuple[str, ...]      # alphabet[0] = blank '_'
    # delta[(q, sym)] = list of (q_next, sym_write, move in {-1, 0, +1})
    delta: Dict[Tuple[str, str], List[Tuple[str, str, int]]]

    @property
    def q_start(self) -> str:
        return self.states[0]

    @property
    def q_acc(self) -> str:
        return self.states[-1]

    @property
    def blank(self) -> str:
        return self.alphabet[0]

    def accepts_in_steps(self, w: str, T: int) -> bool:
        """Exact BFS simulation over configurations for up to T-1 transitions (t=1..T)."""
        tape0 = list(w) + [self.blank] * (T - len(w))
        start_cfg = (self.q_start, 0, tuple(tape0))
        frontier = {start_cfg}
        for _t in range(1, T):
            next_frontier = set()
            for q, pos, tape in frontier:
                if q == self.q_acc:
                    return True
                for q2, sym2, d in self.delta.get((q, tape[pos]), []):
                    pos2 = pos + d
                    if 0 <= pos2 < T:
                        t2 = list(tape)
                        t2[pos] = sym2
                        next_frontier.add((q2, pos2, tuple(t2)))
            frontier = next_frontier
        return any(q == self.q_acc for q, _, _ in frontier)


def compile_cook_tableau(
    M: SingleTapeNTM, w: str, T: int, coupled: bool = True
) -> Tuple[CNF, int]:
    """
    Compile (M, w, T) into Cook's CNF A(w).
    - coupled=True: exact zero-gap coupled transition clauses (sound & complete).
    - coupled=False: naive uncoupled F, G, H disjunctions (demonstrates hybrid-branch bug!).
    """
    l = len(M.alphabet)
    r = len(M.states)
    sym_idx = {s: i for i, s in enumerate(M.alphabet)}
    st_idx = {q: i for i, q in enumerate(M.states)}

    # Variable numbering (1-based)
    # P(s, t, i): s in 0..T-1, t in 0..T-1, i in 0..l-1
    # Q(t, i):    t in 0..T-1, i in 0..r-1
    # S(s, t):    s in 0..T-1, t in 0..T-1
    def P(s: int, t: int, i: int) -> int:
        return 1 + (t * T + s) * l + i

    offset_Q = 1 + T * T * l

    def Q(t: int, i: int) -> int:
        return offset_Q + t * r + i

    offset_S = offset_Q + T * r

    def S(s: int, t: int) -> int:
        return offset_S + t * T + s

    num_vars = offset_S + T * T - 1
    clauses: CNF = []

    # B: Unique head position at each t
    for t in range(T):
        clauses.append(tuple(S(s, t) for s in range(T)))
        for s1 in range(T):
            for s2 in range(s1 + 1, T):
                clauses.append((-S(s1, t), -S(s2, t)))

    # C: Unique symbol at each (s, t)
    for t in range(T):
        for s in range(T):
            clauses.append(tuple(P(s, t, i) for i in range(l)))
            for i1 in range(l):
                for i2 in range(i1 + 1, l):
                    clauses.append((-P(s, t, i1), -P(s, t, i2)))

    # D: Unique state at each t
    for t in range(T):
        clauses.append(tuple(Q(t, i) for i in range(r)))
        for i1 in range(r):
            for i2 in range(i1 + 1, r):
                clauses.append((-Q(t, i1), -Q(t, i2)))

    # E: Initial configuration at t=0
    clauses.append((Q(0, 0),))
    clauses.append((S(0, 0),))
    for s in range(T):
        ch = w[s] if s < len(w) else M.blank
        clauses.append((P(s, 0, sym_idx[ch]),))

    # Frame axiom: unscanned cells unchanged
    for t in range(T - 1):
        for s in range(T):
            for j in range(l):
                clauses.append((S(s, t), -P(s, t, j), P(s, t + 1, j)))

    # Head locality: head moves by d in {-1, 0, +1} within [0, T-1]
    for t in range(T - 1):
        for s in range(T):
            nbrs = [S(s + d, t + 1) for d in (-1, 0, 1) if 0 <= s + d < T]
            clauses.append(tuple([-S(s, t)] + nbrs))

    if coupled:
        # Coupled nondeterministic transitions (forbid every invalid triple)
        for t in range(T - 1):
            for s in range(T):
                for i, qi in enumerate(M.states):
                    for j, sj in enumerate(M.alphabet):
                        allowed = {
                            (st_idx[q2], sym_idx[s2], d)
                            for (q2, s2, d) in M.delta.get((qi, sj), [])
                        }
                        for i2 in range(r):
                            for j2 in range(l):
                                for d in (-1, 0, 1):
                                    if 0 <= s + d < T and (i2, j2, d) not in allowed:
                                        clauses.append(
                                            (
                                                -Q(t, i),
                                                -S(s, t),
                                                -P(s, t, j),
                                                -Q(t + 1, i2),
                                                -P(s, t + 1, j2),
                                                -S(s + d, t + 1),
                                            )
                                        )
    else:
        # Naive uncoupled F, G, H (BUGGY for nondeterminism!)
        for t in range(T - 1):
            for s in range(T):
                for i, qi in enumerate(M.states):
                    for j, sj in enumerate(M.alphabet):
                        trans = [
                            (st_idx[q2], sym_idx[s2], d)
                            for (q2, s2, d) in M.delta.get((qi, sj), [])
                            if 0 <= s + d < T
                        ]
                        if not trans:
                            clauses.append((-Q(t, i), -S(s, t), -P(s, t, j)))
                        else:
                            q_opts = sorted({q2 for q2, _, _ in trans})
                            s_opts = sorted({s2 for _, s2, _ in trans})
                            d_opts = sorted({d for _, _, d in trans})
                            clauses.append(
                                tuple([-Q(t, i), -S(s, t), -P(s, t, j)] + [Q(t + 1, q2) for q2 in q_opts])
                            )
                            clauses.append(
                                tuple([-Q(t, i), -S(s, t), -P(s, t, j)] + [P(s, t + 1, s2) for s2 in s_opts])
                            )
                            clauses.append(
                                tuple([-Q(t, i), -S(s, t), -P(s, t, j)] + [S(s + d, t + 1) for d in d_opts])
                            )

    # I: Acceptance at some time t in 0..T-1
    clauses.append(tuple(Q(t, r - 1) for t in range(T)))

    return clauses, num_vars


def test_cook_theorem1() -> None:
    print("=== TEST 1: Cook (1971) Theorem 1 (Coupled CNF vs Naive Uncoupled Bug) ===")

    # Machine M1: Nondeterministic machine with 2 branches from (q0, '0'):
    #   Branch A: write '1', move right (+1), enter q_check (which moves left and accepts ONLY if cell 0 is '0'!)
    #   Branch B: write '0', stay (0), enter q_dead (loops forever without accepting).
    # For input starting with '0':
    #   - Branch A overwrites cell 0 with '1', moves to cell 1, enters q_check, moves back to cell 0, sees '1', REJECTS!
    #   - Branch B keeps '0', enters q_dead, REJECTS!
    # For input starting with '1':
    #   - Deterministic move to q_acc! (So M1 accepts iff w starts with '1'.)
    M1 = SingleTapeNTM(
        states=("q0", "q_check", "q_verify", "q_dead", "q_acc"),
        alphabet=("_", "0", "1"),
        delta={
            ("q0", "0"): [("q_check", "1", +1), ("q_dead", "0", 0)],
            ("q0", "1"): [("q_acc", "1", 0)],
            ("q0", "_"): [("q_dead", "_", 0)],
            ("q_check", "_"): [("q_verify", "_", -1)],
            ("q_check", "0"): [("q_verify", "0", -1)],
            ("q_check", "1"): [("q_verify", "1", -1)],
            ("q_verify", "0"): [("q_acc", "0", 0)],
            ("q_verify", "1"): [("q_dead", "1", 0)],
            ("q_verify", "_"): [("q_dead", "_", 0)],
            ("q_dead", "_"): [("q_dead", "_", 0)],
            ("q_dead", "0"): [("q_dead", "0", 0)],
            ("q_dead", "1"): [("q_dead", "1", 0)],
            ("q_acc", "_"): [("q_acc", "_", 0)],
            ("q_acc", "0"): [("q_acc", "0", 0)],
            ("q_acc", "1"): [("q_acc", "1", 0)],
        },
    )

    T = 4
    # 1a. Verify coupled CNF & 3-CNF on all strings of length 1..2
    tested = 0
    for length in (1, 2):
        for bits in itertools.product("01", repeat=length):
            w = "".join(bits)
            truth = M1.accepts_in_steps(w, T)
            cnf, nvars = compile_cook_tableau(M1, w, T, coupled=True)
            sol = dpll_solve(cnf, nvars)
            sat = sol is not None
            assert sat == truth, f"Coupled CNF mismatch on {w!r}: truth={truth}, sat={sat}"
            if sat:
                assert verify_cnf_assignment(cnf, sol)
            cnf3, nvars3 = tseitin_to_3cnf(cnf, nvars)
            assert all(len(c) <= 3 for c in cnf3)
            sol3 = dpll_solve(cnf3, nvars3, priority_max_var=nvars)
            assert (sol3 is not None) == truth, f"3-CNF mismatch on {w!r}"
            if sol3 is not None:
                assert verify_cnf_assignment(cnf3, sol3)
            tested += 1

    # 1b. Demonstrate explicit counterexample where naive uncoupled F & G & H is UNSOUND!
    w_bug = "0"
    assert not M1.accepts_in_steps(w_bug, T), "M1 must reject '0'"
    buggy_cnf, buggy_nvars = compile_cook_tableau(M1, w_bug, T, coupled=False)
    buggy_sol = dpll_solve(buggy_cnf, buggy_nvars)
    assert buggy_sol is not None and verify_cnf_assignment(buggy_cnf, buggy_sol), (
        "Expected naive uncoupled F & G & H to produce a spurious hybrid SAT solution!"
    )

    print(f"  [PASS] Coupled CNF + Tseitin 3-CNF agreed with exact NTM on {tested}/{tested} inputs.")
    print(f"  [PASS] Confirmed cross-branch mixing bug: naive uncoupled F&G&H falsely satisfies rejected input {w_bug!r}!")


# =============================================================================
# 3. Cook (1971) Theorem 2: DNF -> D_3 Splitting & Rigid Subgraph Gadgets H_i
# =============================================================================

Term = Tuple[int, ...]   # conjunction of signed literals
DNF = List[Term]


def eval_dnf(dnf: DNF, assign: Dict[int, bool]) -> bool:
    for term in dnf:
        if all((assign[abs(l)] if l > 0 else not assign[abs(l)]) for l in term):
            return True
    return False


def is_dnf_tautology(dnf: DNF, vars_list: List[int]) -> bool:
    for bits in itertools.product((False, True), repeat=len(vars_list)):
        assign = dict(zip(vars_list, bits))
        if not eval_dnf(dnf, assign):
            return False
    return True


def split_dnf_to_d3(dnf: DNF, max_var: int) -> Tuple[DNF, int]:
    """Cook (1971) Theorem 2 Step 1: exact DNF -> D_3 tautology-preserving split."""
    queue = list(dnf)
    out: DNF = []
    next_v = max_var + 1
    while queue:
        term = queue.pop(0)
        if len(term) <= 3:
            out.append(term)
        else:
            p = next_v
            next_v += 1
            out.append((-p, term[0], term[1]))
            queue.append((p,) + term[2:])
    return out, next_v - 1


def has_k_clique_in_cook_g2(d3: DNF) -> bool:
    """
    Check whether G_1 = K_k embeds in Cook's G_2 (with one vertex per literal in each term).
    Since G_2 is k-partite with parts U_i = {u_{i,1}, u_{i,2}, u_{i,3}}, any k-clique picks
    one literal from each term with no complementary pair {x, -x}.
    """
    k = len(d3)
    padded = [list(t) + [t[-1]] * (3 - len(t)) for t in d3]
    for choice in itertools.product(range(3), repeat=k):
        chosen_lits = [padded[i][choice[i]] for i in range(k)]
        # Consistent iff no literal and its negation both appear
        lit_set = set(chosen_lits)
        if all(-l not in lit_set for l in lit_set):
            return True
    return False


def verify_rigid_gadget_inequalities(k: int) -> None:
    """Verify our explicit O(k^3) rigid gadget inequalities for Cook's Theorem 2."""
    M = 3 * k + 2
    c = {i: M + i for i in range(1, k + 1)}
    L = {i: 4 * k * k + 10 * k * (k + 1 - i) for i in range(1, k + 1)}

    max_non_attach_deg = max(c[r] - 1 for r in range(1, k + 1))
    for i in range(1, k + 1):
        deg_vi = (k - 1) + (c[i] - 1) + L[i]
        # 1. Cannot map v_i to any non-attachment vertex in G_2'
        assert deg_vi > max_non_attach_deg, f"Degree separation failed at i={i}"
        # 2. Check every wrong attachment r != i is blocked by either clique size or degree
        for r in range(1, k + 1):
            if r == i:
                continue
            max_deg_urj = 3 * (k - 1) + (c[r] - 1) + L[r]
            max_clique_urj = max(k, c[r])
            blocked_by_clique = c[i] > max_clique_urj
            blocked_by_degree = deg_vi > max_deg_urj
            assert blocked_by_clique or blocked_by_degree, (
                f"Gadget failed to block v_{i} -> u_{r,j} for k={k}"
            )


def test_cook_theorem2() -> None:
    print("=== TEST 2: Cook (1971) Theorem 2 (DNF -> D_3 & Rigid Gadgets H_i) ===")
    rng = random.Random(1971)
    taut_count = 0
    n_trials = 300
    for _ in range(n_trials):
        nvars = rng.randint(2, 4)
        nterms = rng.randint(2, 6)
        dnf: DNF = []
        for _t in range(nterms):
            width = rng.randint(1, 5)
            lits = tuple(rng.choice([-1, 1]) * rng.randint(1, nvars) for _ in range(width))
            dnf.append(lits)
        t1 = is_dnf_tautology(dnf, list(range(1, nvars + 1)))
        d3, max_v = split_dnf_to_d3(dnf, nvars)
        assert all(len(t) <= 3 for t in d3)
        t2 = is_dnf_tautology(d3, list(range(1, max_v + 1)))
        assert t1 == t2, f"DNF -> D_3 mismatch: {dnf} -> {d3}"
        # Also verify G_1 embeds in G_2 iff d3 is NOT a tautology
        embeds = has_k_clique_in_cook_g2(d3)
        assert embeds == (not t2), f"D_3 -> Subgraph mismatch on {d3}"
        if t1:
            taut_count += 1

    for k in range(1, 12):
        verify_rigid_gadget_inequalities(k)

    print(
        f"  [PASS] DNF -> D_3 -> Subgraph equivalence verified on {n_trials}/{n_trials} random formulas "
        f"({taut_count} tautologies, {n_trials - taut_count} non-tautologies)."
    )
    print("  [PASS] Explicit O(k^3) rigid gadget inequalities verified for all k in 1..11.")


# =============================================================================
# 4. Baker, Gill & Solovay (1975) Finite-Stage Simulator (Theorems 3 & 7)
# =============================================================================

OracleFn = Callable[[str], bool]


def lex_strings(n: int) -> Iterable[str]:
    for bits in itertools.product("01", repeat=n):
        yield "".join(bits)


def test_bgs_theorem3() -> None:
    print("=== TEST 3: BGS (1975) Theorem 3 Finite-Stage Diagonalization (P^B != NP^B) ===")

    # 5 concrete deterministic polynomial-time oracle machines P_1..P_5
    # Each returns (decision_bool, list_of_queries) respecting strict bound p_i(n) = i + n^i
    def P1(x: str, oracle: OracleFn) -> Tuple[bool, List[str]]:
        # Always accepts without querying
        return True, []

    def P2(x: str, oracle: OracleFn) -> Tuple[bool, List[str]]:
        # Always rejects without querying
        return False, []

    def P3(x: str, oracle: OracleFn) -> Tuple[bool, List[str]]:
        # Queries 0^n and 1^n and accepts iff either is in oracle
        q1, q2 = "0" * len(x), "1" * len(x)
        return (oracle(q1) or oracle(q2)), [q1, q2]

    def P4(x: str, oracle: OracleFn) -> Tuple[bool, List[str]]:
        # Queries first n^2 strings of length n in lexicographical order
        n = len(x)
        qs = []
        found = False
        for k, s in enumerate(lex_strings(n)):
            if k >= n * n:
                break
            qs.append(s)
            if oracle(s):
                found = True
        return found, qs

    def P5(x: str, oracle: OracleFn) -> Tuple[bool, List[str]]:
        # Adaptive machine: queries 0^(n+1), then based on answer queries 0^n or 1^n, plus a short string
        n = len(x)
        qs = ["0" * (n + 1), "0"]
        b1 = oracle(qs[0])
        _ = oracle(qs[1])
        q3 = ("1" * n) if b1 else ("0" * (n - 1) + "1")
        qs.append(q3)
        return (not oracle(q3)), qs

    machines = [
        (1, lambda n: 1 + n, P1),
        (2, lambda n: 2 + n * n, P2),
        (3, lambda n: 3 + n**3, P3),
        (4, lambda n: 4 + n**2, P4),
        (5, lambda n: 5 + n**2, P5),
    ]

    B: Set[str] = set()
    n_prev = 0
    stage_records: List[Tuple[int, int, Callable, bool]] = []

    for idx, p_bound, M in machines:
        # Choose least n > n_prev with p_bound(n) < 2^n
        n = n_prev + 1
        while not (p_bound(n) < (1 << n)):
            n += 1
        x = "0" * n
        B_snapshot = set(B)
        decision, queries = M(x, lambda q, snap=B_snapshot: q in snap)
        assert len(queries) < p_bound(n) < (1 << n)
        assert all(len(q) < (1 << n) for q in queries)
        if not decision:
            qset = set(queries)
            y_star = next(s for s in lex_strings(n) if s not in qset)
            B.add(y_star)
        # Note: in our finite-stage test we use n_next = max(max query len, n) + 1
        # (in BGS paper n_{i+1} = 2^n, which bounds max query len < p_i(n) < 2^n;
        # we check both that max query len < 2^n and keep n_prev manageable for Python).
        max_qlen = max((len(q) for q in queries), default=0)
        assert max_qlen < (1 << n)
        n_prev = max(n, max_qlen)
        stage_records.append((idx, n, M, decision))

    # Final global verification against the COMPLETED oracle B:
    for idx, n, M, stage_decision in stage_records:
        x = "0" * n
        final_decision, _ = M(x, lambda q: q in B)
        # Preservation invariant: final run matches stage run identically!
        assert final_decision == stage_decision, f"Preservation violated at stage {idx}"
        # Diagonalization invariant: P_i^B(0^n) != 1_{L(B)}(0^n)
        in_LB = any(len(y) == n for y in B)
        assert final_decision != in_LB, f"Diagonalization failed at stage {idx}"

    print(f"  [PASS] All {len(stage_records)}/{len(stage_records)} stages preserved query answers and defeated P_i^B on L(B).")


def test_bgs_theorem7() -> None:
    print("=== TEST 4: BGS (1975) Theorem 7 Finite-Stage Promise & Interleaved Diagonalization ===")
    # Verify exact-one-bit promise invariant on '0'-prefixed strings:
    # For every m in 1..N_max, F has EXACTLY ONE string of form '0' + y + b (|y|=m, b in {0,1}).
    F: Set[str] = set()
    n_prev = 0

    def det_M1(x: str, oracle: OracleFn) -> Tuple[bool, List[str]]:
        # Queries 0 + 0^n + 0
        q = "0" + "0" * len(x) + "0"
        return oracle(q), [q]

    def det_M2(x: str, oracle: OracleFn) -> Tuple[bool, List[str]]:
        # Always accepts
        return True, []

    # Nondeterministic machine NP1: guesses 1 string of length n, accepts iff '1'+y in F
    # Nondeterministic machine NP2: accepts iff '1'+'0'*n not in F (actually wait: accepts on 0^n without querying '1'-strings!)
    def np_M1_branches(x: str) -> List[Callable[[OracleFn], Tuple[bool, List[str]]]]:
        n = len(x)
        # Two branches: branch 0 queries '1'+'0'*n and accepts iff in F; branch 1 always rejects.
        return [
            lambda oracle, q="1" + "0" * n: (oracle(q), [q]),
            lambda oracle: (False, []),
        ]

    def np_M2_branches(x: str) -> List[Callable[[OracleFn], Tuple[bool, List[str]]]]:
        n = len(x)
        # Branch 0 queries '1'+'0'*n and accepts iff NOT in F.
        return [
            lambda oracle, q="1" + "0" * n: (not oracle(q), [q]),
        ]

    odd_records = []
    even_records = []
    max_len_finalized = 0

    # Stage 1 (odd): diagonalize det_M1 against L1(F)
    # Stage 2 (even): diagonalize np_M1 against L2(F)
    # Stage 3 (odd): diagonalize det_M2 against L1(F)
    # Stage 4 (even): diagonalize np_M2 against L2(F)
    stages = [
        ("odd", 1, det_M1),
        ("even", 1, np_M1_branches),
        ("odd", 2, det_M2),
        ("even", 2, np_M2_branches),
    ]

    for kind, idx, M in stages:
        n = n_prev + 2
        while (n * n + 2) >= (1 << n):
            n += 1
        # Finalize all non-diagonalization lengths m in (max_len_finalized, n+2]
        horizon = n + 2
        if kind == "odd":
            for m in range(max_len_finalized + 1, horizon + 1):
                if m != n:
                    F.add("0" + "0" * m + "0")
            snap = set(F)
            dec, qs = M("0" * n, lambda q, s=snap: q in s)
            qset = set(qs)
            if dec:
                y_star = next(y for y in lex_strings(n) if ("0" + y + "1") not in qset)
                F.add("0" + y_star + "1")
            else:
                y_star = next(y for y in lex_strings(n) if ("0" + y + "0") not in qset)
                F.add("0" + y_star + "0")
            odd_records.append((idx, n, M, dec))
        else:
            for m in range(max_len_finalized + 1, horizon + 1):
                F.add("0" + "0" * m + "0")
            snap = set(F)
            branches = M("0" * n)
            acc_path_qs = None
            for br in branches:
                ok, qs = br(lambda q, s=snap: q in s)
                if ok:
                    acc_path_qs = set(qs)
                    break
            if acc_path_qs is not None:
                y_star = next(y for y in lex_strings(n) if ("1" + y) not in acc_path_qs)
                F.add("1" + y_star)
                even_records.append((idx, n, M, True))
            else:
                even_records.append((idx, n, M, False))
        max_len_finalized = horizon
        n_prev = horizon

    # Verify exact-one-bit promise at EVERY m in 1..max_len_finalized
    for m in range(1, max_len_finalized + 1):
        matches = [s for s in F if s.startswith("0") and len(s) == m + 2]
        assert len(matches) == 1, f"Promise violated at m={m}: {matches}"

    # Verify L1(F) defeats every simulated deterministic machine P_i^F
    for idx, n, M, stage_dec in odd_records:
        final_dec, _ = M("0" * n, lambda q: q in F)
        assert final_dec == stage_dec
        in_L1 = any(s.startswith("0") and len(s) == n + 2 and s.endswith("0") for s in F)
        in_comp_L1 = any(s.startswith("0") and len(s) == n + 2 and s.endswith("1") for s in F)
        assert in_L1 != in_comp_L1  # Witnessed in BOTH NP^F and coNP^F!
        assert final_dec != in_L1

    # Verify L2(F) defeats every simulated nondeterministic machine NP_i^F
    for idx, n, M, stage_acc in even_records:
        branches = M("0" * n)
        final_acc = any(br(lambda q: q in F)[0] for br in branches)
        assert final_acc == stage_acc
        in_L2 = not any(s.startswith("1") and len(s) == n + 1 for s in F)
        assert final_acc != in_L2

    print(
        f"  [PASS] Exact-one-bit promise verified for all m=1..{max_len_finalized}; "
        f"L1(F) defeated {len(odd_records)}/{len(odd_records)} P_i^F and "
        f"L2(F) defeated {len(even_records)}/{len(even_records)} NP_i^F."
    )


if __name__ == "__main__":
    test_cook_theorem1()
    test_cook_theorem2()
    test_bgs_theorem3()
    test_bgs_theorem7()
    print("\nALL PHASE 1 STEP 1 COMPUTATIONAL VERIFICATIONS PASSED.")
