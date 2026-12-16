---
title: "Hybrid logical clock"
slug: "zNyYBEFKUqVLXYnH9i75cM1"
source_url: "https://notes.andymatuschak.org/zNyYBEFKUqVLXYnH9i75cM1"
fetched_at: "2026-12-16T10:55:41Z"
---

# Hybrid logical clock

A distributed clock which preserves logical ordering and which roughly approximates physical time. That is, like a Lamport clock, it allows us to capture causation: if event A happened before event B, the clock value for A will definitely be less than that of B.  It *doesn’t* allow us to say the converse (i.e. that if one clock value is smaller than another, then the former definitely happened before the latter). But a hybrid logical clock makes the converse *approximately* true by bounding the logical clock value to be quite close to the physical clock value.

The causation property allows these clocks to be used for space-efficient syncing mechanisms when [[zFJo4Xj8Lo4kjrustUjqh6S:::Building local-first apps]].

The clock representation has two components: `l` and `c`; the former is meant to represent physical time; the latter is used to capture causality when `l` is ambiguous. `l` is always maintained at the maximum of local physical time and the latest-known remote event. `c` is incremented whenever `l` is ambiguous and reset whenever `l` changes.

The algorithm:
![](BearImages/B1F4C6AD-C698-4937-B3E7-210DC8A0FB14/94090241-BF52-46CD-A734-1E4C6E9BA565.png)

HLCs can be made to fit into 64 bits by expressing the timestamp as a 32-bit second, a 16-bit fractional second, and using a 16-bit value for `c`, which should be more than enough. This allows up to 65536 events in the same 15µs interval, or an event every roughly 2ns. That should be enough under most circumstances, though to prevent fingerprinting browsers may round their time representations to the nearest millisecond, in which case this 64-bit representation would allow for one event every 15µs, which might not be enough for a tight loop.

---

Q. What does “hybrid” refer to in “hybrid logical clock”?
A. It’s approximately a physical clock, too, and its value is partially determined by physical clocks. [☉](orbit://task/0kR42l_LQYWRwd45SL1vqQ)

Q. How do hybrid logical clocks improve upon physical clocks?
A. By guaranteeing strong (one-way) causal ordering guarantees. [☉](orbit://task/jo8ZB6KQQveXUZMN2wg3-w)

Q. How do hybrid logical clocks improve upon Lamport/logical clocks?
A. They closely approximate physical time, which is often important for program semantics and debugging. [☉](orbit://task/er5Vvj2HTK-JlWfO9FE-pw)

Q. In what way are hybrid logical clocks more efficient than vector clocks?
A. Uses bounded space. [☉](orbit://task/MG5-kTzATXa3pM4lhTv5TA)

Q. In what way are hybrid logical clocks more convenient than vector clocks?
A. They closely approximate physical time. [☉](orbit://task/07caza75RgeWAcJCG4AXjw)

Q. In what key way are hybrid logical clocks *less* powerful than vector clocks?
A. They can’t strictly guarantee that if A’s clock value is less than B, then A happened before B—though they approximate this quite closely. [☉](orbit://task/YB6io2tLSQuVAAN9smh63w)

Q. Why is the strong one-way causal ordering of hybrid logical clocks particularly useful for distributed systems?
A. It allows for consistent global snapshots (i.e. find all events which occurred before X time). [☉](orbit://task/XaJdffZSSTGMXiJwy0Obrg)

Q. What is the strong guarantee made by hybrid logical clocks?
A. If A happened before B, then A’s clock value is less than B’s clock value. [☉](orbit://task/xePvj7dYRwGNevfxm6GGRw)

Q. What is the approximate ordering guarantee made by hybrid logical clocks?
A. The logical value of an event is close to the physical time of the event, so it’s *approximately* true that if A’s clock value is less than B’s clock value, then A happened before B. [☉](orbit://task/m9pK6xj8RjSAWNt2I_a-5Q)

Q. What are the two components of a hybrid logical clock’s value?
A. $l$, approximating physical time; and $c$, a simple counter used to capture causality when $l$ is ambiguous. [☉](orbit://task/Of6H_Jx9QWidtdCxjsZJHA)

Q. How is a hybrid logical clock’s $l$ value updated when sending or receiving messages?
A. It’s updated to the maximum of the constituents and the local physical time. [☉](orbit://task/VLIW2RVQTQKphCTnrc9KpA)

Q. How is a hybrid logical clock’s $c$ value updated when sending or receiving messages?
A. It’s reset when $l$ is changing and incremented by 1 over the last largest value’s $c$ otherwise. [☉](orbit://task/sP2q5TQXSJCFEQapem7JnQ)

Q. Why can’t a hybrid logical clock’s $c$ overflow, practically speaking?
A. When physical time advances, $c$ resets. So it only increases continually when one system’s clock is “far behind” another’s. [☉](orbit://task/HlIEoVK_SEm5_fvjFWGO6A)

Q. In what circumstance can a hybrid logical clock’s $c$ overflow?
A. When the local physical time is far behind that of a remote machine. [☉](orbit://task/xJXxAhbKRHeV8ay7b00tXQ)

Q. What problem might you have if you use hybrid logical clock values generated on separate machines as primary keys?
A. The values are not guaranteed to be unique across nodes; monotonicity is only a local guarantee. [☉](orbit://task/jfQrSMJ9Q0K8OGPBlxn-kw)

## References

Kulkarni, S., Demirbas, M., Madeppa, D., & Avva, B. (2014). *Logical Physical Clocks and Consistent Snapshots in Globally Distributed Databases*.




