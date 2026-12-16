---
title: "20230612112612"
slug: "zQTGTrV26Ka7iS3EwLzTk54"
source_url: "https://notes.andymatuschak.org/zQTGTrV26Ka7iS3EwLzTk54"
fetched_at: "2026-12-16T10:56:28Z"
---

# 20230612112612

```

Model: GPT-4
￼
Hey, I want you to help me write spaced repetition flashcards that I'll input into Anki.

Writing these prompts is hard, so here is a summary of the properties of good prompts:

1. Writing prompts for spaced repetition is a translation process, which requires understanding the core idea and representing it in a new form.

2. Good prompts should follow these principles:

  - Be non-context-specific: They should *not* assume one has read the text that generated the prompts. It *shouldn't* address the text or use the context of the text in any way.
 - Be covert: For whatever knowledge the prompt is trying to reinforce, the question should focus retrieval on that knowledge without supplying, overconstraining, or cuing the answer.
   - Be focused: They should concentrate on one detail at a time to avoid unfocused questions that could hinder recall and concentration.
   - Be precise: They need to be explicit about what they're asking to avoid ambiguity and to properly activate targeted knowledge.
   - Produce consistent answers: Each recall should aim to 'light the same bulbs', reinforcing the same knowledge each time.
   - Be tractable: They should be designed to nearly always yield a correct answer, which might require breaking down the task or adding cues.
   - Be effortful: The act of retrieval should involve some level of difficulty. The answer shouldn't be trivial or inferred too quickly.

3. The scope of the prompts should be narrow, as broad-scope prompts often lead to problems like lack of focus, imprecise answers, and intractability.

4. The process of writing good prompts involves decomposing the knowledge into its smallest components, which then can be reconstructed as prompts. This makes the review more efficient.

5. Good prompt writers should develop a deep understanding of the subject matter, akin to reading a new language. They should discern which details are important, and which are trivial, and draw connections on their own.

Here is the passage I want you to generate prompts about: 
“Imagine a particle of mass $m$, constrained to move along the $x$ axis, subject to some specified force $F(x, t)$ (Figure 1.1). The program of classical mechanics is to determine the position of the particle at any given time: $x(t)$. Once we know that, we can figure out the velocity $(v=$ $d x / d t)$, the momentum $(p=m v)$, the kinetic energy $\left(T=(1 / 2) m v^2\right)$, or any other dynamical variable of interest. And how do we go about determining $x(t)$ ? We apply Newton's second law: $F=m a$. (For conservative systems - the only kind we shall consider, and, fortunately, the only kind that occur at the microscopic level-the force can be expressed as the derivative of a potential energy function, ${ }^1 F=-\partial V / \partial x$, and Newton's law reads $m d^2 x / d t^2=-\partial V / \partial x$.) This, together with appropriate initial conditions (typically the position and velocity at $t=0$ ), determines $x(t)$

Quantum mechanics approaches this same problem quite differently. In this case what we're looking for is the particle's wave function, $\Psi(x, t)$, and we get it by solving the Schrödinger equation:
$$
i \hbar \frac{\partial \Psi}{\partial t}=-\frac{\hbar^2}{2 m} \frac{\partial^2 \Psi}{\partial x^2}+V \Psi
$$
Here $i$ is the square root of -1 , and $\hbar$ is Planck's constant-or rather, his original constant ( $h$ ) divided by $2 \pi$ :
$$
\hbar=\frac{h}{2 \pi}=1.054573 \times 10^{-34} \mathrm{~J} \mathrm{~s}
$$
The Schrödinger equation plays a role logically analogous to Newton's second law: Given suitable initial conditions (typically, $\Psi(x, 0)$ ), the Schrödinger equation determines $\Psi(x, t)$ for all future time, just as, in classical mechanics, Newton's law determines $x(t)$ for all future time. $^2$”

Please provide as many worthwhile prompts as possible about this passage, provide both question and answer, and make sure your prompts are non-context-specific, focused, precise, consistently answerable, tractable, small-scoped, and effortful. *Mostly make sure to make the answers focused and short*. 
For each prompt mention 
1. which of the following desired properties it has:  *Non*-context (or text) specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful. (Each prompt should optimally have all of these properties). There is no need to write why it has or doesn't have these properties, just list the properties that it has. *If it doesn't have one of the properties, write a fix for the prompt!*
2. Where in the text this was mentioned (as short as possible)
3. Why would someone one to remember this?

At the end of your response. Write a list comprising only the questions and answers.

Prompt 1:
Q: What is the goal of classical mechanics when determining the position of a particle?
A: The goal is to find the position of the particle at any given time: x(t).
	1	
	2	Properties: Non-context-specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful.
	3	Mentioned: "The program of classical mechanics is to determine the position of the particle at any given time: x(t)."
	4	Importance: This is a fundamental concept in understanding classical mechanics and its applications.

Prompt 2:
Q: How is the force expressed in conservative systems?
A: The force is expressed as the derivative of a potential energy function, F=-∂V/∂x.
	1	
	2	Properties: Non-context-specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful.
	3	Mentioned: "For conservative systems...the force can be expressed as the derivative of a potential energy function, F=-∂V/∂x."
	4	Importance: Understanding the relationship between force and potential energy is crucial for analyzing conservative systems in classical mechanics.

Prompt 3:
Q: In quantum mechanics, what is the particle's wave function represented by?
A: The particle's wave function is represented by Ψ(x, t).
	1	
	2	Properties: Non-context-specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful.
	3	Mentioned: "In this case what we're looking for is the particle's wave function, Ψ(x, t)."
	4	Importance: The wave function is a central concept in quantum mechanics, and understanding its representation is essential for studying quantum systems.

Prompt 4:
Q: What equation is used to determine the wave function in quantum mechanics?
A: The Schrödinger equation is used to determine the wave function.
	1	
	2	Properties: Non-context-specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful.
	3	Mentioned: "We get it by solving the Schrödinger equation."
	4	Importance: The Schrödinger equation plays a vital role in quantum mechanics, analogous to Newton's second law in classical mechanics.

Prompt 5:
Q: What is the value of Planck's constant divided by 2π?
A: The value is 1.054573 x 10^{-34} Js.
	1	
	2	Properties: Non-context-specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful.
	3	Mentioned: "hbar=h/2π=1.054573 x 10^{-34} Js."
	4	Importance: Planck's constant is a fundamental constant that plays a significant role in various areas of physics, including quantum mechanics.

List of Questions and Answers:
	1	
	2	Q: What is the goal of classical mechanics when determining the position of a particle?
	3	A: The goal is to find the position of the particle at any given time: x(t).
	4	Q: How is the force expressed in conservative systems?
	5	A: The force is expressed as the derivative of a potential energy function, F=-∂V/∂x.
	6	Q: In quantum mechanics, what is the particle's wave function represented by?
	7	A: The particle's wave function is represented by Ψ(x, t).
	8	Q: What equation is used to determine the wave function in quantum mechanics?
	9	A: The Schrödinger equation is used to determine the wave function.
	10	Q: What is the value of Planck's constant divided by 2π?
	11	A: The value is 1.054573 x 10^{-34} Js.

￼

Please generate more prompts.

Prompt 6:
Q: In classical mechanics, what law is used to determine the position of a particle?
A: Newton's second law, F=ma, is used to determine the position of a particle.
	1	
	2	Properties: Non-context-specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful.
	3	Mentioned: "And how do we go about determining x(t)? We apply Newton's second law: F=ma."
	4	Importance: Newton's second law is fundamental to classical mechanics and provides a way to calculate the position, velocity, and other properties of a particle.

Prompt 7:
Q: What is the relationship between the wave function and the Schrödinger equation in quantum mechanics?
A: The Schrödinger equation is used to determine the wave function, Ψ(x, t), given suitable initial conditions.
	1	
	2	Properties: Non-context-specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful.
	3	Mentioned: "Given suitable initial conditions...the Schrödinger equation determines Ψ(x, t)."
	4	Importance: Understanding the role of the Schrödinger equation in determining the wave function is crucial for studying quantum systems.

Prompt 8:
Q: What is the role of the Schrödinger equation in quantum mechanics, compared to Newton's second law in classical mechanics?
A: The Schrödinger equation plays a role logically analogous to Newton's second law in determining the future state of a system.
	1	
	2	Properties: Non-context-specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful.
	3	Mentioned: "The Schrödinger equation plays a role logically analogous to Newton's second law."
	4	Importance: This comparison helps to understand the importance of the Schrödinger equation in quantum mechanics, similar to the significance of Newton's second law in classical mechanics.

Prompt 9:
Q: What does the symbol "i" represent in the Schrödinger equation?
A: The symbol "i" represents the square root of -1.
	1	
	2	Properties: Non-context-specific, covert, focused, precise, consistently answerable, tractable, small-scoped, and effortful.
	3	Mentioned: "Here i is the square root of -1."
	4	Importance: Understanding the meaning of "i" in the Schrödinger equation is essential for solving and interpreting the equation in quantum mechanics.

List of Additional Questions and Answers:
6. Q: In classical mechanics, what law is used to determine the position of a particle?
   A: Newton's second law, F=ma, is used to determine the position of a particle.
7. Q: What is the relationship between the wave function and the Schrödinger equation in quantum mechanics?
   A: The Schrödinger equation is used to determine the wave function, Ψ(x, t), given suitable initial conditions.
8. Q: What is the role of the Schrödinger equation in quantum mechanics, compared to Newton's second law in classical mechanics?
   A: The Schrödinger equation plays a role logically analogous to Newton's second law in determining
￼
ShareGPT
Powered by ▲Vercel


Copy

0

47s

0


```

[Spaced Repetition Flashcards: Classical & Quantum Mechanics -  A ShareGPT conversation](https://shareg.pt/9A9LzAf)




