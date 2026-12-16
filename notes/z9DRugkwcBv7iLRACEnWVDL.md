---
title: "Readers answer Execute Program’s prompts by executing a program"
slug: "z9DRugkwcBv7iLRACEnWVDL"
source_url: "https://notes.andymatuschak.org/z9DRugkwcBv7iLRACEnWVDL"
fetched_at: "2026-12-16T10:48:22Z"
---

# Readers answer Execute Program’s prompts by executing a program

Like the [[zKPv6qkSErdRGqyryvgS2wS:::Mnemonic medium]], Execute Program’s lessons interleave prose with interactive prompts. But the central conceit which gives Execute Program its namesake is that every interaction involves executing a program inside an embedded interpreter. In fact, [[zYCRKm7HujiD6CNtcC9gnmk:::Execute Program doesn’t have non-executable prompts]].

For instance, a lesson might include several paragraphs introducing the notion that in SQL, you can select only a specific column by using `SELECT column_name`. Then it might offer this prompt:

    exec(`CREATE TABLE cats (name STRING, age INTEGER)`);
    exec(`INSERT INTO cats (name, age) VALUES (“Boromir”, 3), (“Aragorn”, 15)`);
    exec(`SELECT name FROM cats`)
    > 

The reader’s cursor is positioned on the final line; they’re meant to enter what the expression on the first line will evaluate to. Execute Program then evaluates the reader’s input expression (i.e. as Javascript) and compares the resulting value to the test value.

This *looks* like a Quizlet-style flashcard, in which one must type in the correct answer, but it’s not. It’s a real interpreter, which will really evaluate your program. So you can write `[{name: “Boromir”}, {name: “Aragorn”}]` or `[“Boromir”, “Aragorn”].map(n => ({name: n})`—both are correct. I like that this design model puts the lessons closer to an authentic context: [[z2etsLyP1LJUwNDPCwvRdUG:::Enabling environments focus on doing what’s enabled]].

More complex prompts, called “problems,” provide readers with a source listing and a “goal expression”—the desired value for the last line. For example:

    function adds2(input: number) {
    }
    adds2(4)

    // GOAL: 6

The reader is meant to modify the source listing so that the goal expression is produced. When the reader’s ready, they execute their program; it’s evaluated and its output is compared to the goal value.

A related, more ambitious conceit: [[zFS2bUsK1vzv1M7cYcMFdCV:::What might it mean to situate games like Shenzhen I/O inside pro environments like an IDE?]]

Also related: [[zLNcy2JiH3AGNaZjYkHzK9P:::Executable books]]

---

Q. Execute Program’s prompts ask readers to input an answer. How is this interaction different from Quizlet’s?
A. The answer is evaluated in a real interpreter, not just compared verbatim. [☉](orbit://task/3LmuNVRFWrS4nOObXgbqfQ)

Q. Why does it matter that readers’ answers to Execute Program’s prompts are evaluated, not just compared verbatim?
A. It allows readers some authentic flexibility in solving the prompts. [☉](orbit://task/BmIhpAJITwuH5HX65bwDbA)

---




