---
title: "Inventing on Principle - [[Bret Victor]]"
slug: "z7KnWQumLHDQBz6hgrLfnLi"
source_url: "https://notes.andymatuschak.org/z7KnWQumLHDQBz6hgrLfnLi"
fetched_at: "2026-12-16T10:47:15Z"
---

# Inventing on Principle - [[Bret Victor]]

January 20, 2012

It’s interesting that this talk is so often cited as being *about* the amazing dynamic media prototypes… but the point of the talk, for Bret, is to suggest “how you should live your life.” He suggests following *a guiding principle*—something “important, necessary, and right”, rather than “doing what you love” or metrics. And because it’s a roomful of engineers, he uses his work on tools for thought as an example: “creators need an immediate connection to what they create.”

### Programming demo 1: hanami

Q. How does Bret summarize his “principle”? “Creators need…”
A. Creators need an immediate connection to what they’re creating. [☉](orbit://task/J29wAN3mR123y8t91TVn9g)

“So much of creation is discovery, and you can’t discover anything if you can’t {see what you’re doing}.” [☉](orbit://task/cYgcNli7SYieAzIGbZ8-uQ)

Q. Apart from realtime previews, how else does Bret link the code editor and canvas in his hanami example?
A. Opt+hover code to see what’s drawn; opt+hover canvas to see where that code is drawn [☉](orbit://task/NcmbAqIWQQG9eaKa_iadWg)

Q. Principle-based justification for opt+hover interaction on canvas in hanami example?
A. You can use it to quickly jump around to different parts of the code, so that you can *try ideas as you think of them*. (Delaying the feedback loop disrupts the connection, leading to “thoughts we can’t think”) [☉](orbit://task/9mCYj1sHS2uqxPQDg4Reig)

Q. Bret’s principle of immediate connection “is all about” creating an environment where you can do what to your ideas?
A. **Nurture** them, take care of them, feed their growth [☉](orbit://task/82EdNW8eR16Z5tw3IjVv_w)

### Programming demo 2: platformer

Q. To find the right bounciness for the Braid character, what three approaches does Bret demonstrate?
A. 1) change value, attempt jump via game controls; 2) change value while manipulating time slider; 3) change value while observing time mapped into space [☉](orbit://task/yAylLB0gRlGn2SuYQgXjow)

Q. Bret makes the point that changing or commenting out his platformer’s code suggests other types of games. What three examples does he demonstrate?
A. 1) fiddle with gravity to fly; 2) comment out left movement to simulate “Don’t Look Back”; 3) jumping flips gravity [☉](orbit://task/poIKwvevROKJf3qzsvWvIw)

Q. What’s the *point* of Bret demonstrating how changing his game code suggests other games? (One point he says; another I think he intends)
A. “Being able to try ideas as you think of them”—but I note that the tight connection *suggests* ideas before you might explicitly think of them. [☉](orbit://task/058u_hhJR2SFWspXf74zyA)

### Programming demo 3: binary search

Q. What striking visual transition does Bret make in his argument that binary search in code violates his principle?
A. He provides a lush visual illustration of the algorithm, which makes perfect sense, then shows the code—which is illegible by comparison. [☉](orbit://task/qAnyjjIARFa3cHxOloc-EQ)

Bret on binary search in code: “You can’t see anything here. I see the word ‘array’, but {I don’t actually *see an array*!}” [☉](orbit://task/3WaBVqAaR5OT0QVmJ2MvvA)

Q. Bret complains that in order to write code like binary search, you have to do what, cognitively? His proposed fix?
A. Imagine what the code *would* do—“play computer.” He suggests that since we’re writing this code on a computer, why can’t *it* show us? [☉](orbit://task/W3HjQYNaQvC7DzxlbnU_Vw)

Q. How is a loop visualized in Bret’s binary search demo?
A. multiple columns, separated by a pipe [☉](orbit://task/VhLwYhcJQMiiOOZ-FojP2g)

Q. What three programming examples does Bret show?
A. hanami, platformer, binary search [☉](orbit://task/Sayd3HT_TMyXqx-FrNH-3w)

### Demo 4: circuit simulator

Q. Bret makes the point that he doesn’t see his principle as being about programming. What two examples does he show to illustrate this?
A. A circuit simulator, and an animation tool [☉](orbit://task/S8xxVyKPSh6wbowL5FkSkQ)

Q. In Bret’s circuit simulator, what affordance does he provide to support comparison of voltages at two different nodes?
A. When mousing over one node, it’s overlayed in “shadow” on all other nodes; a vertical line helps you align x-axis positions [☉](orbit://task/IDOB8w-2StiHqCO-jVVplg)

Q. In Bret’s circuit simulator, what unusual affordance helps users find the correct values when adjusting parameters?
A. The voltage plots change as parameters are adjusted, but the pre-change plot remains as a “shadow” to support comparison. [☉](orbit://task/dZ56jCQiQNGkkm72uWLEEA)

Q. “Two golden rules” of information design demonstrated by circuit simulator?
A. Show the data; show comparisons. [☉](orbit://task/_qsPferVRy-kZlnKKlYxYA)

Q. How does Bret illustrate replacing/augmenting circuit symbols in his simulator?
A. With a dynamic plot of current through that component, behaving like the voltage plots. [☉](orbit://task/Efnxq_GnSdCCQuR94onp4A)

Bret suggests that his circuit visualizer is a *new representation* of circuits, except that “instead of being made out of {little squiggly symbols, it’s *made out of data*}”. [☉](orbit://task/QJ-YBd0ARLWIPtrXLCX0iA)

Q. Why does Bret suggest we use “squiggly symbols” for circuit components in the first place?
A. “They’re easy to draw with pencil on paper.” (i.e. and we’ve not reconsidered them for the new medium) [☉](orbit://task/UZXooY3xT6G0AnrJ-K9Ajg)

Q. Bret’s historical argument as to why programming violates his principles?
A. Programming is derived from FORTRAN and ALGOL, designed for punchcards (no interactivity); C was designed for teletypes (no video displays—just a teletype). [☉](orbit://task/bZdnKzcxQryTtL6NEifZUw)

Bret defines a teletype as “{a fancy typewriter that types back}” [☉](orbit://task/YSO7HoBJSQeVI8CyPI7Ziw)

Q. Bret’s criticism of REPLs as “interactive programming”?
A. It’s still situated within the conceptual limits of a *teletype emulator*! [☉](orbit://task/8LqCkj2MSE63zt-rY5y4PA)

### Demo 5: animation

Q. How does Bret demonstrate the poverty of animating in Flash?
A. Trying to animate a leaf wafting to the ground by manually creating keyframes and tweening. (“It looks like billiard balls”) [☉](orbit://task/mad2Xdn5RCeFP58VmWTELA)

Q. Bret’s key design intuition motivating his animation prototype?
A. He can kind of *perform* what he wants with his hand—but Flash can’t listen to his hand. [☉](orbit://task/HR_1JKyATrOmWsuchtiKLg)

Q. Visualize the layout of Bret’s animation tool
A. Timeline at top, layer and property list at left, canvas filling frame, transient tool windows overlaid [☉](orbit://task/mL-ewikfQtGbzFH_BupvNw)

Q. How are individual layers moved in Bret’s tool?
A. Choose layer with left thumb; right hand directly manipulates layer (I believe this sets the position for that time and all later times) [☉](orbit://task/krZl8uJoTNWO6LEtg42dag)

Q. How does Bret animate the leaf’s position in his animation prototype?
A. Starts the timeline playing, then in realtime, directly performs leaf’s position through direct manipulation [☉](orbit://task/nDHGDnhARTKBTXpeZ5ntGw)

Q. How does Bret animate the leaf’s *angle* in his animation prototype?
A. Pulls out a rotation control (thumb on leaf; drag radial control from properties list), then performs rotation while the leaf animates is position [☉](orbit://task/_tlL_RZBT2CaiMePMavSag)

Q. How does Bret remove the ephemeral control windows in his animation prototype?
A. “Throw” them off-screen [☉](orbit://task/WFyBfrazS_mog0bOtd-INg)

Q. Describe the complex interaction which allows Bret to create a parallax pan in his animation prototype.
A. Creates a “layer list” palette by dragging out from a layer with his right hand, and sliding his finger over the other layers he wants to include with his left; adjusts the sensitivity of the background layers by sliding on their rows in the list; drags out a horizontal dragger from properties list; then performs live while timeline plays [☉](orbit://task/nSV1eIgRQ6WqWmjSN8Bsew)

Q. What past experience inspired Bret to make the animation tool?
A. He tried to make a scene like the one he demo’d. He storyboarded and scored it, but found Flash too cumbersome to make it. [☉](orbit://task/UynpgwzMQQmrbXlW0ef9pw)

### Motivation

Q. One way Bret contrasts his approach is by explaining what happens when he sees something violate his principle.
A. He doesn’t see that as an opportunity (unlike makers—“I’m excited by finding a problem to solve; I’m not in this for the joy of making things.”); he sees a *moral wrong* and feels a *responsibility* to fix it. [☉](orbit://task/L3xdKWX3QdCwbyWsacWdTg)

Q. What is Bret’s exhortation to his audience regarding activism?
A. Dedicating one’s life to fighting for a cause is not just for social activism; technologists can recognize a wrong and fight by inventing. [☉](orbit://task/hARQ3qF8QoiCo5ZpYeijHw)

### Examples of others

Q. Give some examples of how Larry Tesler invented a new kind of text editor (Gypsy) to support his principle.
A. e.g. modeless selection (click and drag), cut/copy/paste; typing a letter (without modifier) always inserts the letter [☉](orbit://task/pNRLduviSDGEfw_tBKZBmg)

Q. Why does Bret argue that it would be misleading for a biography to say “Larry Tesler invented cut/copy/paste”?
A. It was a “reaction to a particular cultural context”, intended to change culture in a particular way. (consider also how it’s misleading to describe Engelbart as the inventor of the mouse) [☉](orbit://task/e_EuP3LjTSWj2yYHGpv8_g)

Q. How does Bret contrast Edison’s invention of the phonograph with Tesler’s invention of cut/copy/paste?
A. Edison was pursuing novelty; “he didn’t have cultural intent”, as Larry did. [☉](orbit://task/SVV5kOWkTI-bCdWouG0I5g)

Q. Why does Bret suggest it’s misleading to say that “Larry solved the problem of modeless text selection?”
A. Nobody else saw that as a problem: he *identified*  it as a problem. [☉](orbit://task/lKtJ-M1hR0uRX8W5llQY2A)

Q. The “principle” Bret suggests Engelbart followed?
A. Enabling mankind to address its urgent problems. (i.e. computers are not interesting for their own sake, as many technologists feel) [☉](orbit://task/um2PhR6dRom7c2fgorAhyQ)

Q. Alan Kay’s “principle”, according to Bret?
A. “Amplify human reach, and bring new ways of thinking to a faltering civilization that desperately needed it.” [☉](orbit://task/MTQltVekQhWfvONo8uLvIg)

### “Your motivation”

(as a technologist) “The world will try to make you define yourself by {a skill}.” [☉](orbit://task/19dVNxZNSISZjM00zXwk2A)

“If you want to spend your life {pursuing excellence in practicing a skill}, … that is the path of {the craftsman}.” [☉](orbit://task/Pqm0q1JtRZqSFGx3fQ-umA)

Q. How does Bret distinguish between “the path of the problem solver” and the path he’s advocating?
A. The problem solver picks an open problem (or “needs in the market”), works on it for a while, makes a contribution, then you choose another problem, etc. The path he’s advocating involvesn fighting for a deeply-held cause, a problem which generally wouldn’t be recognized by others. [☉](orbit://task/jqe__1uxR6-RQBzPTeqfCg)

Q. The two “paths” which Bret suggests technologists will have placed before them by society?
A. “the craftsman”, “the problem solver” [☉](orbit://task/A2fifXaLQzSz3g5sQsAUdg)

Q. Bret’s argument for avoiding specialization, in identifying one’s principles?
A. Working on just a single skills makes it difficult to get a broad enough range of experiences to help you distill your principle. [☉](orbit://task/P4c593OUQES-ixiAExey6A)

### Insight

Q. Bret’s criticism of “making things simpler” or “more powerful” as principles?
A. They’re too vague. You need an insight for action: “creators need immediate connection to what they’re creating”, not just “creators need powerful tools.” [☉](orbit://task/RQDRpKAkReeDW5eWd-0TmA)

“If your guiding principle {embodies a specific insight}, it will guide you, and you will always know if what you’re doing is right.” [☉](orbit://task/9kxe3ew2RuqlWzAnVffy8Q)

Q. Use Bret’s advice about properties of effective principles to criticize the principles he presents for Kay and Engelbart.
A. Both lack a specific insight as stated; they’re more like “people need more powerful tools”—nice, but not practically useful enough. [☉](orbit://task/Qn-QPvuiQ5KP1FQ-CuKg3w)




