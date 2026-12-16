---
title: "Living in coding agents all day is like living in Slack all day"
slug: "zFRvzwKjfH3reGEPWA9EFue"
source_url: "https://notes.andymatuschak.org/zFRvzwKjfH3reGEPWA9EFue"
fetched_at: "2026-12-16T10:51:50Z"
---

# Living in coding agents all day is like living in Slack all day

When I’m in execution mode, I’m used to giving my complete, undivided attention to a software development environment. That worked fine with tab-completion models, and even when I used agents in a subordinate capacity while remaining the primary “driver”. But when I’m delegating most of the implementation work to agents, I *can’t* give the implementation my complete, undivided attention. It’s a mistake to try! If I use a single focused agent, I’m stuck busy-waiting. So I spin up many agents in parallel, and spend my day dancing between them. That leaves me fragmented, frenetic, constantly purging and reconstituting my working memory.

I finally realized: oh, no wonder I hate this—I’m basically spending all day living in Slack! I’m having an endless series of tiny, low-quality interactions, tensed in vigilance, polling and grasping for the next message. There’s no space for ideas or reflective thought, and little space for using any deep technical expertise either. The worst of both worlds!

The cure for Slack-brain is well known: you’ve got to focus on something that can actually benefit from your undivided attention, disable most notifs, and batch your Slack-checking to every hour or three. I want to do that for my agents. Instead of giving my complete, undivided attention to the task of building software, I want to put most of my attention on tasks like writing clear spec and architecture docs, thinking through problems we encounter through use, etc. Then, as a secondary process, in a handful of sessions throughout the day, I can unblock and review and tune agent work.

This means I’ve got to get my agents to a place where they can run without being blocked for an hour or more. That seems very doable! 30 minutes is pretty common already. The most common blocker now is that I often need to close the agent’s iteration loop: I need to manually perform some gesture to exercise a feature, and I need to describe any visual problems I see. I/O, basically. I often get stuck doing this repeatedly, as the agent tries various fixes, and I have to tell it “no, still broken”, etc. This situation sucks both practically, because the agent can’t work efficiently, and aesthetically, because I’m turning myself into a dumb I/O driver. So I want to adopt a very low tolerance for this kind of looping: if I find myself closing the model’s loop, I should stop and fix that meta-problem.

Another common problem is that the agent’s done, but then I review the code, ask it to simplify a bunch of stuff, ask it to refactor, etc. That doesn’t take so long, and then I need to re-review and re-test everything before we can continue. We want to aim to have the agent do absolutely everything it can before “returning control” to us: spawn simplification and review subagents, run exhaustive end-to-end UI automation tests, etc. We want to turn patterns in our feedback and review comments into documentation. Ideally, most of the time, everything’s buttoned up by the time it’s handed back to us. When we do leave review comments, we shouldn’t need to re-test.

Operationally, I can get ever closer to this ideal by checking my agent tabs at the top of every hour. If any are blocked unfinished on me for more than 15m, I consider that a meta-issue to be resolved. Once that’s working reliably, I check every two hours, then every three.

Last year, I moved from living in a text editor with tab-completion to living in Conductor with dedicated (but very manual) agent orchestration tools. Now my goal is to move up the stack again to live in Linear, writing detailed specs, thinking about how to shape the product, and reviewing complete units of agent work. And maybe, from there, to Pico.




