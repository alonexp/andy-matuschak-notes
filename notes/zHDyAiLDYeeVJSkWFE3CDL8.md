---
title: "RSA cryptography"
slug: "zHDyAiLDYeeVJSkWFE3CDL8"
source_url: "https://notes.andymatuschak.org/zHDyAiLDYeeVJSkWFE3CDL8"
fetched_at: "2026-12-16T10:52:36Z"
---

# RSA cryptography

p, q: two random secret primes
n := p q
d: random number such that 1 &lt; d &lt; n - 1
e: a number such that d e ≡ 1 (mod (p-1)(q-1)).

Q. What does $n$ represent in the RSA formulation?
A. $p \\cdot q$ [☉](orbit://task/i2TNmp1YQ66t3CFRNEcZ6A)

Q. How is $d$ defined in the RSA formulation?
A. A random number s.t. $1 &lt; d &lt; n - 1$ [☉](orbit://task/GBzQIZOkT2KVd-KTE5M8oA)

Q. How is $e$ defined in the RSA formulation?
A. A number such that $d \\cdot e (\\mod (p - 1)(q - 1)) = 1$ [☉](orbit://task/_6DeER5iSHWLT_7IgOjfIg)

Q. How is the public key defined in RSA?
A. $(e, n)$ [☉](orbit://task/LuyGQxouSN6tKHyxTcnpGw)

Q. How is the private key defined in RSA?
A. $d$ (i.e. a random number between 1 and $pq - 1$) [☉](orbit://task/llcdDiDgT2q5sXC51QWt7g)

Q. How to encrypt a message $m$ using RSA?
A. $m^e \\mod n$ [☉](orbit://task/xncCGoA0S6SS5r8hwdgHTg)

Q. How to decrypt a message $c$ using RSA?
A. $c^d \\mod n$ [☉](orbit://task/eRFhilQOS2qMuF1M-aULeA)




