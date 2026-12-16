---
title: "2026-02-27 Patreon letter - Interface invention and the accidental tyranny of programmers"
slug: "zCkDw4GqSCDWshv52PyyJAY"
source_url: "https://notes.andymatuschak.org/zCkDw4GqSCDWshv52PyyJAY"
fetched_at: "2026-12-16T10:50:10Z"
---

# 2026-02-27 Patreon letter - Interface invention and the accidental tyranny of programmers

Why are bold, imaginative interfaces so rare, and how do we get more of them?

Powerful new user interfaces have utterly transformed disciplines. I’m talking about new interactive representations, new dynamic media forms. Non-linear video editors! Computational lab notebooks! Hypermedia! Spreadsheets! Visual effects graphs! Bidirectionally editable audio transcripts! Such wonders. But I think we've barely scratched the surface. Despite all the manic energy of the tech industry, and all the prestigious human-computer interaction conferences, the pace of meaningful invention in user interfaces is remarkably slow, and the level of imagination remarkably tame. I want new answers, new questions, and ideally both at once.

As a programmer, this has been a year of uncanny miracles, a cartoonish hockey stick on whatever graph you care to draw. Coding agents have made the work of software truly unrecognizable. That’s a familiar story by now. But I see another story unfolding, too—a shift in the work of imagination, one which I hope will bring us a wave of new ideas.

## The accidental tyranny of programmers

In the early days of the personal computer, transformative user interfaces were invented by field-crossing weirdos: Engelbart, Sutherland, Kay, Simonyi, Atkinson. They had PhDs in the sciences—building anything was so hard then—but they were also wildly imaginative designers.

Years passed, and demand for software grew much faster than the supply of polymathic genius inventors. By the ’80s, software interfaces were still being created by programmers, but increasingly, by programmers without the pioneers' intuitive powers of design. Outrageously user-hostile interfaces proliferated, filled with technical jargon. In 1999, Alan Cooper published a landmark book on the problem, aptly titled *The Inmates Are Running The Asylum*. He proposed a new kind of practitioner—the interaction designer—aimed at deeply understanding user needs and the design patterns of our new computational material. The designer would work with the programmer to collaboratively fit form with requirement.

Today, we rarely see interfaces as bad as the ones Cooper laments. Most modern software really does make a strong effort to understand user needs. Software teams do usually include a specialized designer. Even when they don’t, interface design patterns and practices have spread so widely that many programmers can create tolerable interfaces on their own.

But I say: the inmates are still running the asylum. Cooper was worried about an accidental tyranny of programmers subjecting people to comically bad user interfaces. Fine—largely solved. I’m worried that an accidental tyranny of programmers has held back invention in user interfaces.

I want weird, courageous, idiosyncratic, alien. Yes, yes, we’re living through the astounding advent of machine intelligence. That’s plenty alien. But I’m talking about interfaces: representations, interactions, ways of seeing and manipulating. Chatbots are astounding computationally, but so far we’ve crammed that power into interfaces barely evolved beyond IRC clients I used as a teenager. Where is the invention?

I think the central problem is this: *invention in the dynamic medium requires too much programming*. To invent a new user interface, you need both imaginative design skill and fluent technical skill. Very few people possess both.

Worse, even those two usually aren’t enough. Much interface invention [also requires deep domain insight](https://numinous.productions/ttft/#how-to-invent-hindu-arabic-numerals). Consider Steinberg inventing the timeline editor (in Cubase) after years as a musician and producer, or Bricklin inventing the dynamic spreadsheet (VisiCalc) while at Harvard Business School.

Of those skills, you might suppose that bold new user interfaces are mostly bottlenecked on imaginative design work and deep domain insight. If so, you might expect to see those skills most emphasized in the culture. But if you visit community events around interface invention, or "the future of personal computers", or an academic human-computer interaction department, you'll quickly notice that almost everybody is a programmer by training. And they’re also programmers *by culture.* Most will have studied at a formal, analytical science program, not the wild-eyed studios of design school. Not incidentally, that includes me.

I suspect we’re in this situation because of a deep asymmetry between these skills. Programming without design or domain insight *can* yield working interfaces—though often boring or flawed ones—while design or domain insights without programming gets stuck on the drawing board. So, at least for solo invention, roughly all working interfaces are created by programmers... who may or may not also have the other skills. If new interfaces are mostly bottlenecked on imaginative design work and deep domain insight, this asymmetry puts selection pressure on the wrong skill.

When I complain about the slow pace of interface invention, people often tell me that this is really a problem with the market. Mass consumers will reward easy, familiar interfaces, not weird, novel ones. The low-hanging fruit has been picked. Everyone’s following the same boring B2B SaaS playbook. It’s a lucrative and competitive industry now, instead of the deeply nerdy culture it used to be. Who said novel interfaces were a good thing, anyway?

I don’t buy it. Or rather: those objections are true, and they do explain why the median user interface is boring. But “future of computing” meetups and human-computer interaction conferences are full of people who don’t care about those forces. There are plenty of people in these scenes yearning to express a novel personal vision, building their own castles in the clouds. It’s just that—with love, as part of that scene—the results are too often underwhelming. I think this is because the scene is wildly overweight on programming, and underweight on design and domain insight.

## Teamwork in the asylum

Cooper thought we could fix the industry through specialization. We'll have programmers working together with designers. Maybe one of them will have domain insight, or maybe a product manager will. This has worked out fine for most software. Most software is theme and variation, professionals applying well-known patterns. Novelty would get in the way. But this essay is about *invention*—and there, I think specialization has worked much less well.

Teams put non-programmers in a position of dependency by default. If a designer wants to invent a novel interface, they usually can’t make a working prototype without pitching others to help. It's tough pitching, too: they have to show something fake, and lean on their colleagues’ imagination to fill in the blanks. For designers with modest programming skills, prototyping often remains too slow and difficult to justify the opportunity cost. I’ve seen designers stuck here for years, often referencing some concept they can’t get out of their head, but never able to realize it in a form others can understand.

It might sound like the problem is that designers are constantly pitching brilliant ideas, but they’re getting shot down by short-sighted management or technical staff. The deeper problem is that this dynamic tends to prevent the ideas from ever becoming brilliant in the first place. Why would we expect that people can develop and pitch a great idea for a novel interface without using, and iterating upon, a real working version of that interface? Non-programming designers are trying to invent something in an interactive, computational medium—without being able to make something meaningfully interactive or computational. So much of invention is about intimacy with the materials, about tight feedback, about sensitive observation in authentic use.

It's a catch-22: to enter into proper dialogue with their medium, a non-programmer needs to get help from a programmer. That generally requires making their idea at least somewhat legible and compelling. But if they're doing something truly novel, they often can't make their invention legible and compelling without being in that close dialogue with their medium.

It’s a bad situation for programmers, too. They become inadvertent gatekeepers. I've been in this position with colleagues. They explain their idea; I probe and riff, but I still don't really see what they see in it. Then, to oversimplify, I've got two bad options. I can demur, which often leaves my teammate effectively blocked. Or I can acquiesce, subordinating my own priorities to an idea that seems (rightly or wrongly) less promising than the ones I'm already addressing. Being a generalist actually makes me more tyrannical in these situations, because I always have my own design ideas I could be developing.

I think all this partly explains why modern software design culture often emphasizes visual craftsmanship, rather than novel dynamic representations or interactions. Visuals are a domain where designers can tinker intuitively, without the frustration of depending on others to explore each new idea. It’s the design equivalent of an alienated programmer over-fixating on “code quality”. Each practice is fine and necessary, in appropriate quantities, but can easily become a self-protective retreat from the medium’s true potential.

## 2025: cracks in the walls

It's probably obvious by now where I'm going. I think coding agents will end the accidental tyranny of programmers in interface invention. I think designers and domain experts will increasingly free themselves from their dependence on programmers in the early stages of invention. They'll finally be able to get their hands on the dynamic medium, to iterate and prototype concepts directly.

I've seen it! I spent 2025 collaborating with two talented designers. Their story with coding agents this past year parallels my own wild experience of transformation—but I think the impact on my collaborators is much more exciting. Unlike me, these two started their careers in design and spent formative years in arts culture. They can program a bit, but the process is (was!) slow and difficult enough to pose a significant barrier.

At the start of 2025, coding models could implement small one-off design ideas, but the outputs would fall apart after a few iterations. By spring, agents could integrate simple ideas into the team’s prototype system. That escalated rapidly—wildly—in the fall. One collaborator told me this was the turning point for them: for the first time in their career, they were committing major features directly into the team’s primary codebase.

By the end of the year, my collaborators routinely used coding models to prototype novel interface ideas, often alongside novel technical architecture, with sustained iteration across weeks. I’ll often check my messages in the morning and find some stunningly elaborate prototype, condensed from dreams in a single late-night fugue.

For many months, our interface sketches gestured at an exotic interactive content layout system. We’d been shying away from integrating it into our prototypes—it had the air of a big scary project. I woke one morning to a working implementation: one designer and an army of coding agents figured it out together overnight. That very same week, I watched with amazement as the other designer transformed pencil sketches of a dynamic 3D data visualization into a captivating prototype running against real case study data.

This arc has totally changed the nature of our collaboration. At the start of the year, my collaborators mostly had to "go through me" to get their ideas prototyped at enough fidelity to seriously use. With three people designing and one person programming, there just wasn't enough programming to go around. That’s tough for everyone: it turns me into a gatekeeper, and my colleagues into salespeople. But now, increasingly, they can tinker with ideas in their own prototypes.

On a couple occasions, my collaborators prototyped an idea, and I could see: gosh, you were gesturing at this a while ago, and I didn't get it! Now I don't have to get it. I’m not blocking early expression and iteration. And like I described earlier, this story isn't only about me being too dense to appreciate the beautiful early ideas my collaborators are sharing. Often a designer can't really understand their own inkling until they can get their hands on it and tinker with it. Coding agents have created a safe space for noodling when ideas aren't yet coherent. The old dynamic demanded much more clarity and legibility up front.

The new dynamic is astounding, inspiring. And it’s clearly a source of childlike creative joy for my collaborators. One of them, Nio Ono, shared this on their experience:

> Vibe coding unlocked something in my mind or latent personality matrix. I am reminded of descriptions by people who feel they were fundamentally changed by martial arts or some esoteric practice, like something inside of me realigned and connected me to an inner conduit of energy that had lain dormant.
> …
> I feel unleashed in a way that changes my sense of self. There is an unambiguous before and after. … I feel free to act! To express myself! … “I feel the body electric” is as perfect a summation of this feeling as anything.

Every designer I know has spent ages haunted by beautiful ideas without enough “buy-in” to try properly. Well: now they can just try things out themselves. I have to imagine that every dream-addled designer is champing at the bit, sick of waiting around for others to express their ideas.

I wonder how different Ted Nelson’s story might have been in this world. You might not think of him as a “designer”, but I do: he gave us the term “hypertext” and spent fifty years chasing a parallel universe’s world wide web, one in which every piece of writing exists in a living network with everything that references it. He had the wild imagination I want to see in this scene. And he certainly had deep domain insights. He didn’t have the technical skills to prototype his ideas, so he wrote whole books about them, pushing the concepts further and further without the real feedback he needed from the medium. He spent his whole career fighting for the buy-in necessary to experience his own ideas. When those systems finally got implemented, after decades of struggle, they weren’t as powerful or compelling as advertised. But that shouldn’t surprise us: invention takes iteration. He didn’t have that opportunity. What if he had?

## Shipping is not the bottleneck I care about

The tech world is drowning in noise about coding agents. Some say: computer science undergrads are screwed; "idea guys" will build and ship everything by themselves! Others say: that's hype; vibe-coded software looks good but collapses when you try to use it seriously.

Whatever. What I want is more imagination and invention in user interfaces. And for that, coding agents can make a huge difference even if non-programmers can't bring their prototypes all the way to production. The bottleneck isn't that we're constantly seeing amazing new interface prototypes and research systems, yet the foolish market just won't bring those systems to production. That would be a good problem to have. I'm more focused on increasing the imaginative flow into the funnel.

That early stage puts less pressure on software quality. A prototype has to be real enough to let the designer feel how their ideas play out in an authentic context—ideally with real data and use—and to communicate clearly to others. Coding agents are already good enough to produce that level of prototype for some ideas, and their expressive range is expanding rapidly.

High-fidelity prototypes can mitigate another barrier to team invention: who pays for all this dreaming? One traditional answer: the dreamer. Someone gets captured by an illegible nascent yearning and forgoes Big Tech pay or sacrifices their weekends to chase it for a while, until they can tell a decent story to funders. It’s much harder to coordinate that situation for multiple people at once. So, again, these dreamers are usually solo programmers, since programmers can make something functional on their own. But if designers can make working prototypes, we can use a model more like film, where an idea might gestate with a single self-sacrificing writer–director, until it’s compelling enough to bring in more specialists.

And then, once there’s a team, high-fidelity prototypes communicate ideas about dynamic media much more effectively than what most designers use now. Unlike static artboards and click-through demos, these prototypes can clearly specify novel dynamic behavior. Bas Ording invented iOS's inertial scrolling and rubber-banding using Macromedia Director prototypes with hacked-together scripts. None of that code shipped—and who cares? It defined the essential feel of computing for a generation.

## Surviving a vibe-coded prototype

To design continuous interactions like iOS's scrolling mechanics, you have to get your hands on the material and really feel it. But you can get pretty far with an isolated prototype—for iOS scrolling, I’m told that was a simple contact list. To design a more complex tool or workflow, you need to experience your idea as it interacts with the real problems it’s supposed to solve. You need to really live in your system. That's a higher bar. Those prototypes often involve considerations like databases, networking, deployment, sync, multi-user support, migrations, etc.

[One popular AI benchmark asks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/): how long an engineering task can I delegate to an unsupervised AI? For prototyping, I’ve been watching a key related metric: how long can humans use agents to iterate (without technical supervision) before the codebase collapses, broken and unmaintainable? I saw that number move from a few hours to a few weeks over the past year. Much of that improvement came from the models getting smarter, but my sense is that some came from experience and strategy. Small process improvements can make a big impact on a prototype's longevity.[^1]

But it’s been much harder to deal with their aesthetic and cognitive impact. Working with coding agents all day leaves my attention fragmented, unfocused, impulsive. I’m busy-waiting, bouncing between five different workspace tabs, constantly flushing and reconstituting my working memory. I’m moving quickly, but I’m never in flow.

Nio shared these comments on that feeling—a striking counterpoint to their jubilant notes I excerpted earlier:

> I live in an eternal present. No memory, no plan. Every minute my attention lunges at something else. It’s hard to recount what even happened these last few months. For all this activity, I feel bereft of outcomes or memories. I feel disembodied, so my embodied life is in disrepair. My home is my screen, so my living space is dusty and incomplete. I feel robbed of agency. I can scarcely recognize my own goals, let alone act on them. It’s like forgetting a past life. The world feels like a blurry backdrop for my screens. It’s all desktop wallpaper.

There’s a deep pleasure in making something “by hand”, replaced here by a kind of anxious scattered freneticism. Building has become so easy that it’s now an oddly dangerous temptation. My collaborators and I have all found ourselves accidentally volleying with agents as a way to avoid thinking carefully about a difficult problem.

## What now?

Those costs are real. But my collaborators and I endure them because coding agents are great news for designers and great news for invention. Even as an experienced programmer, I move so much faster with them that I'm tackling ideas I wouldn't have tried a year ago. But, like so many watching these changes, I’m now grappling with some uneasy questions about my own practice.

I've spent more than two thirds of my life programming, and a little over a third doing inventive design work. So I suppose it shouldn’t be a surprise that I’m still a much stronger technologist than I am an inventor. I think the modest success I've had in the latter role is mostly due to my generalist skillset, rather than the reach of my imagination. Designer–programmers are fairly rare, and that has given me an unusual advantage. I think—in fact, I hope—that this advantage will mostly disappear in the next few years.

Where will that leave me? My technical skills may still be relevant if I find myself doing deep engineering work, but interface invention usually isn't very demanding along that axis. If I’m honest, I don't think I’m as imaginative as the designers I most admire. My expressive range for visual representations is much narrower. I move more slowly when rendering and iterating on interface ideas.

Some of that difference is just a matter of having much less practice than peers who have spent their whole careers rendering and consuming visuals. That’s part of what I mean when I say that the interface invention scene is overweight on programming and underweight on design. But by “design”, I also mean something broader than professional practice. I mean bold imagination and inspired creative energy. Plenty of programmers have that energy. But most of what programming culture instills and rewards is more analytical and pragmatic.  

My decades as a programmer reinforced a formal mindset that seems to act against wild-eyed generativity. My mind automatically moves toward abstraction, toward generalization. I deeply understand how computers work; I instinctively track the conflicts and ambiguities implied by new ideas. All this formal culture gives me a superpower when it’s time to systematize. I can receive a vague, ill-defined idea from a collaborator, then ask the questions and make the inferences which allow it to actually work coherently. But that mindset puts too much pressure on very early ideas. I envy the way that some of my designer friends can throw spaghetti against the wall, tinkering with an appealing idea without worrying about the formal rules it implies.

So: what now?

We’ve spent decades building human-computer interaction programs that mostly look like computer science departments with design electives. But if we’re moving towards a world where invention is bottlenecked more on imagination than on technical expertise, we may have that backwards. We’d need programs which look more like art school with technical electives—learning to develop ideas from intuition before being able to express them precisely, to discover by playing with the material.

Or, taking seriously the need for deep domain insight, should these programs be designed around dual enrollment in some other discipline? Maybe now is finally the time for that long-held dream of true computer literacy: should we focus on enabling domain experts with idiosyncratic ideas to make their own tools and representations, rather than centralizing this work within a separate profession? The tech industry has certainly mobilized in that direction. There’s a wild froth of startups competing to wrap all this coding agent magic into something useful to non-programmers. But it seems to me that they’re so caught up in the manic race that they’re not thinking very hard: these tools are mostly just simple wrappers around the basic chatbot experience. This space is in need of powerful new paradigms, both for software itself and for the interfaces we use to author it. With enough imagination, perhaps we can theorize and invent ourselves into irrelevance.

As for myself and others in this scene who grew up in programming culture: how should we adapt and grow? Is technical fluency necessarily a drag on one’s childlike imagination? In what circumstances? I take some comfort here in history’s great scientists and computing’s founders, in figures like Feynman and Kay. Their stories certainly seem to suggest that these capacities can not only co-exist, but can amplify each other. So my question becomes—urgently—how can I better cultivate that kind of resonance in myself?

---

Thanks to Frank Lantz, James Anthony, Joshua Horowitz, Ken Kocienda, Marc ten Bosch, Mills Baker, Nio Ono, and Taylor Rogalski for helpful discussion and feedback on this essay.



[^1]&#x3A; A few practices that helped us increase the lifespan of our prototypes:

*   **Rigorous code for sloppy prototypes.** When hand-coding prototypes, I'll usually avoid "rigorous" practices like unit tests, type checking, state machines, documentation, and formal data modeling—they tend to get in the way. But with agents, even sloppy prototypes are better with those practices: they provide extra context and guard rails. The agent automates away most of the usual maintenance overhead.
*   **Fractional programming supervision.** Even a small amount of support from an experienced programmer can help the duct tape stay together much longer. And I think this new world makes it easier for non-programmers to ask for this kind of support, because their idea is already partially embodied in a cool prototype—it just might be a bit buggy.
*   **Pace layers**. When working together on the same prototype, we were able to stave off collapse longer by dividing the system into architectural layers, and constraining unreviewed agent code to the outermost layers. Changes to components like the sync system or sensitive domain logic would require review.
*   **Self-supervision**. Today’s coding agents often make poor technical choices and create messes. But, to a limited extent, non-programmers can just ask other agents to tidy things up and simplify the code. All this works better if the model can drive its own feedback loop, e.g. using tests or browser automation.
*   **Read-only programming**. I can't speak Spanish, but I can usually make sense of written Spanish, triangulating from my modest knowledge of Italian and Latin. Likewise, non-programmers can often spot problems in agents' code if they look it over. "Wait, why are you duplicating that logic? This should use that endpoint we already have…”
*   **Accept collapse**. Now that code is very cheap, it’s okay if the codebase intermittently self-destructs, so long as you’ve learned enough to guide the design of your next prototype.


