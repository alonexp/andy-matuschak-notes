---
title: "Pinocchio verifiable computation"
slug: "zwSAXyUPQVk6M7yybXej63"
source_url: "https://notes.andymatuschak.org/zwSAXyUPQVk6M7yybXej63"
fetched_at: "2026-12-16T11:00:54Z"
---

# Pinocchio verifiable computation

Given a QAP with $g$ gates and $m$ variables, we define its constraints by three groups of $m$ polynomials of degree $g$. Because each polynomial can be represented by a vector of its coefficients, we can represent those groups as three $m \\times g$ matrices, $V$, $W$, and $Y$.

For simplicity, I'll gloss over the special cases of the $\\text{one}$ variable and the verifier-fixed input/output variables; we'll just treat all variables the same to see the structure of the proof.

The prover claims that they know some solution $\\vec c$ of length $m$ which will satisfy the QAP. That is, they a know a polynomial $\\vec p$, with roots at $x=1, 2, \\ldots, g$, produced by:
$$\\vec p = (V \\cdot \\vec c) \\cdot (W \\cdot \\vec c) - (Y \\cdot \\vec c) $$
We can evaluate our vector-encoded polynomial $\\vec p$ at some point $x$ in the normal way, i.e.:
$$p(x) = \\vec p*0 + \\vec p*1 x + \\vec p*2 x^2 + \\cdots + \\vec p*g x^g = \\sum*{k = 0}^g \\vec p*k x^k$$
The prover will demonstrate that they know this $p(x)$ by proving that it's divisible by a polynomial $t(x)$ representing the target roots by constructing a witness $h(x) = p(x) / t(x)$ and evaluating it at some secret point $s$.

## Proving that the same witness is used with $V$, $W$, and $Y$.

I'm going to focus on how we demonstrate that the prover is combining the *same* $\\vec c$ with each of $V$, $W$, and $Y$.

### KeyGen

Let $M = \\lbrace 1, \\ldots, m \\rbrace$ (the set of variable indices).

In the KeyGen phase, we publish $\\lbrace [V_k(s)] \\rbrace*{k \\in M}$, $\\lbrace \[W*k(s)] \\rbrace*{k \\in M}$, and $\\lbrace \[Y*k(s)] \\rbrace\_{k \\in M}$ by evaluating each of our QAP polynomials at secret point $s$ within our elliptic group.

Using some secret $\\beta*v$, $\\beta*w$, and $\\beta*y$, we also publish $\\lbrace \[\\beta*v V*k(s)] \\rbrace*{k \\in M}$, $\\lbrace [\beta_w W_k(s)] \\rbrace*{k \\in M}$, and $\\lbrace \[\\beta*y Y*k(s)] \\rbrace*{k \\in M}$. Additionally, for some secret $\\gamma$, we publish $[\gamma]$, $[\beta_v \gamma]$ , $[\beta_w \gamma]$ , and $[\beta_y \gamma]$.

### Prover

The prover uses this secret material to produce:
$$\\begin{align}
\\pi*v &= \\vec c \\cdot \\lbrace \[V*k(s)] \\rbrace*{k \\in M} \\left (\\text {i.e. } \\left \[\\sum*{k=0}^m c*k V*k(s) \\right] \\right )\\
\\pi*w &= \\vec c \\cdot \\lbrace \[W*k(s)] \\rbrace*{k \\in M} \\
\\pi*y &= \\vec c \\cdot \\lbrace [Y_k(s)] \\rbrace*{k \\in M} \\
\\pi*\\beta &= \\vec c \\cdot \\left ( \\lbrace [\beta_vV_k(s)] \\rbrace*{k \\in M} + \\lbrace \[\\beta*wW*k(s)] \\rbrace*{k \\in M} + \\lbrace [\beta_yY_k(s)] \\rbrace\_{k \\in M} \\right )
\\end{align}
$$

### Verifier

Now the verifier "reproduces" this work by constructing the following elliptic pairs:
$$\\begin{align}
B*v &= e(\\pi*v, [\beta_v \gamma]) \\left (\\text {i.e. } \\left [\vec c \cdot \beta_v \gamma \lbrace V_k(s) \rbrace_{k \in M} \right]*T \\right ) \\
B*w &= e(\\pi*w, \[\\beta*w \\gamma]) \\ 
B*y &= e(\\pi*y, [\beta_y \gamma]) \\
\\end{align}$$
And it tests $e(\\pi*\\beta, [\gamma]) \\overset{?}{=} \[B*v + B*w + B*y]\_T$

For simplicity, suppose a designated verifier, i.e. one which knows $s$, $\\beta\_{\*}$, and $\\gamma$.

This verifier constructs the polynomial:
$$B = \\beta*v \\pi*v + \\beta*w \\pi*w




