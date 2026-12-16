---
title: "zk-SNARK"
slug: "zQ4STzSX5ap2h76XYrURkt4"
source_url: "https://notes.andymatuschak.org/zQ4STzSX5ap2h76XYrURkt4"
fetched_at: "2026-12-16T10:56:14Z"
---

# zk-SNARK

SNARK stands for {succinct non-interactive arguments of knowledge}. [☉](orbit://task/oQ_uhLmfSHOYRNxKQQml1A)

![](BearImages/BABD1D33-AD12-40F0-A03B-675B49392E6D/440F9956-80DB-47EB-8D65-5A31A2BD0B54.png)

## R1CS (“Rank-1 constraint system”)

An R1CS is a sequence of groups of three vectors $(a, b, c)$ and a solution vector $s$ such that $(s \\cdot a)(s \\cdot b) - s \\cdot c) = 0$. The vectors have length equal to the total number of variables, including inputs, outputs, and internal variables, plus an extra variable always set to 1. $s$ represents the assignment of values to all those variables.

You can translate a simple algebraic program into a series of constraints like this. For instance, suppose we have a function:

    function x(y, z) {
    	return y * z
    }

The columns of our vectors will represent: `[~one, y, z, ~out]`. We have one gate:

    a = [0, 1, 0, 0]
    b = [0, 0, 1, 0]
    c = [0, 0, 0, 1]

    => y * z - ~out = 0 => y * z = ~out

## QAP (“Quadratic arithmetic program”)

In the R1CS representation, we have a group of three-vectors (a,b,c) for each constraints, with length equal to the number of variables in use by the program. We transform this to groups of polynomial triples (A,B,C). Each group corresponds to one variable. The three polynomials of group N are constructed such that when [A(1), B(1), C(1)] is the Nth index of (a,b,c) for the first gate; at x = 2, the Nth index of (a,b,c) for the second gate; etc. A polynomial with this many zeros will have degree of the number of gates minus one (by the fundamental theory of algebra).

In summary, if we have G gates and V variables:

*   R1CS will have G groups of (a,b,c) vectors of length V
*   QAP will have V groups of three polynomials, each of degree G-1

Our simple multiplication example above has just one gate and four variables, so we’ll have 4 groups of three polynomials, each of degree 0.

*   The first group of polynomials corresponds to ~one; these polynomials should all evaluate to 0 at x=1; so they’re f(x) = 0
*   The second group corresponds to y; the polynomials are f(x) = 1, f(x) = 0, and f(x) = 0
*   The third group corresponds to z; the polynomials are f(x) = 0, f(x) = 1, and f(x) = 0
*   The fourth group corresponds to ~out; the polynomials are f(x) = 0, f(x) = 0, and f(x) = 1.


    A polynomials
    [0]
    [1]
    [0]
    [0]

    B polynomials
    [0]
    [0]
    [1]
    [0]

    C polynomials
    [0]
    [0]
    [0]
    [1]

Now we can construct polynomials using our solution $s$ such that when we evaluate $A . s \* B . s - C . s$ at $x = 1, 2, … G$, we get 0.

In our example above, suppose we want to prove we know the factors of 35. s = [1, 5, 7, 35]. Our dot product polynomials:

    A . s: [5]
    B . s: [7]
    C . s: [35]
    t = A . s * B . s - C . s = [0]

We’ll define Z as the simplest polynomial with zeroes points for each gate: $Z(x) = \\product_i^G (x - i)$.

In the case of our example, `Z = (x - 1) = [1]`. `t / Z = [0]` with no remainder.

It’s pretty weird having a degree zero polynomial in this context. I don’t think I believe this really works.

Resources:

*   [An approximate introduction to how zk-SNARKs are possible](https://vitalik.ca/general/2021/01/26/snarks.html)
*   [What are zk-SNARKs? | Zcash](https://z.cash/technology/zksnarks/)
*   [zkSNARKs in a nutshell | Ethereum Foundation Blog](https://blog.ethereum.org/2016/12/05/zksnarks-in-a-nutshell/)
*   [Quadratic Arithmetic Programs: from Zero to Hero | by Vitalik Buterin | Medium](https://medium.com/@VitalikButerin/quadratic-arithmetic-programs-from-zero-to-hero-f6d558cea649)
*   [STARKs, Part I: Proofs with Polynomials](https://vitalik.ca/general/2017/11/09/starks_part_1.html)
*   [STARKs, Part II: Thank Goodness It’s FRI-day](https://vitalik.ca/general/2017/11/22/starks_part_2.html)
*   [STARKs, Part 3: Into the Weeds](https://vitalik.ca/general/2018/07/21/starks_part_3.html)
*   On commitments:
    *   [KZG polynomial commitments | Dankrad Feist](https://dankradfeist.de/ethereum/2020/06/16/kate-polynomial-commitments.html)
    *   [Understanding PLONK](https://vitalik.ca/general/2019/09/22/plonk.html)
*   On non-interactivity:
    *   <https://en.wikipedia.org/wiki/Fiat–Shamir_heuristic>
*   [Z-Cash paper](https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=6956581)
*   “[Demystifying the Role of zk-SNARKs in Zcash](https://arxiv.org/pdf/2008.00881.pdf)”
    *   the zk-SNARK scheme for Z-Cash: <https://eprint.iacr.org/2013/879.pdf>
    *   … based in turn on [Pinocchio](https://eprint.iacr.org/2013/279.pdf)




