---
title: "AutoTutor"
slug: "z3iR6PS6S8PMjJ9i2Xj9on5"
source_url: "https://notes.andymatuschak.org/z3iR6PS6S8PMjJ9i2Xj9on5"
fetched_at: "2026-12-16T10:45:40Z"
---

# AutoTutor

A family of natural dialogue-based [[zBy91z6f7RW6wn8iagJyCqG:::Intelligent tutoring system]] initially developed by Arthur Graessler but later expanded into many variations by other researchers. These systems frame their ambition as attempting to simulate a human tutor; the initial designs were created to imitate conversational forms and moves observed in a pool of human tutors. Unlike [[zFNsXgqNKRmNCM1J9FBeGFP:::John Anderson]]’s systems, which emphasize problem-solving, these dialogues mostly focus on explanation, implication, inference, and so on.

In most implementations of AutoTutor, each task includes a main question, a glossary of related concepts, a set of expected response elements, anticipated misconceptions, and “a space of discourse moves needed during the conversation (e.g., corrections for misconceptions, answers for definitional questions, hints, hint completions, prompts, prompt completions, a summary).” The conversation is guided by LSA: students’ responses are checked against the expectations; when elements are missing, a cycle of pumping, hinting, prompting, and asserting is triggered.

Q. What’s the 5-step tutoring frame used by AutoTutor?
A. 1. tutor poses question; 2. student attempts; 3. tutor provides feedback; 4. collaborative improvement of response; 5. final check for understanding [☉](orbit://task/7DCEe5-aTziTbmzucHWnRQ)

![](BearImages/15FA9EA1-82A0-4F35-9EF7-0CB829A6040E/FF2A1CC9-470F-413D-8FCA-39E9F89FEE5C.png)
![](BearImages/15FA9EA1-82A0-4F35-9EF7-0CB829A6040E/E29FF6A0-3A0F-4D8B-97F0-ED85D7801CDF.png)

![](BearImages/15FA9EA1-82A0-4F35-9EF7-0CB829A6040E/F3BFD630-9077-4A3E-8359-6A07C81F145C.png)

*   [Video of 2008-era computer literacy AutoTutor](https://www.youtube.com/watch?v=aPcoZPjL2G8)
*   [Video of 2015-era CSAL AutoTutor used for adult literacy, which adds multiple choice input and trialogues to AutoTutor’s traditional free input dialogues](https://www.youtube.com/watch?v=VNyIdlrcGzY)
*   [Video for 2020-era “AutoTutor Read” for adult literacy](https://www.youtube.com/watch?v=5IJFgd_JNd0) (quite similar to 2015 tool)
*   [Index of live demos](https://sites.autotutor.org/mod/url/view.php?id=5383)
    *   [Live demo of adult literacy AutoTutor](https://csal.autotutor.org/index.html?pw=1024&ph=768&LN=Lesson0&guid=154ade4f-7cbb-40c5-b64f-1c2cf5a90918&NS=1&GL=2&lrspassword=ATSitesForALL&lrs=https://xapilrs.x-in-y.com/sitesofat/xapi/&lrslogin=ATSitesForALL&lrspassword=ATSitesForALL&&asatlrslogin=a79030cc-2dc7-4686-8571-aa264fb81e14&asatlrspassword=a79030cc-2dc7-4686-8571-aa264fb81e14&asatlrslogin=a79030cc-2dc7-4686-8571-aa264fb81e14&asatlrspassword=a79030cc-2dc7-4686-8571-aa264fb81e14&email=root%40localhost&fullname=Friend%20%20&classID=ARC001&objID=6033&lessonTitle=First%20Lesson&secodEmail=&siteName=https%3A%2F%2Fsites.autotutor.org)

## Impressions

My sense is that the explicit systems around detecting and choosing conversational moves will mostly give way to prompt engineering in an era of [[zBe9vHWwqLoyaeA7eJfLnBA:::Large language models]]. AutoTutor implementations have mostly used pre-deep-learning strategies for modeling students; responses are mostly canned. Yet there are important structural insights captured in the tutoring methods specified by the architecture here. It’s interesting to consider how the tutoring insights represented by AutoTutor’s approach might be translated to a more versatile LLM-based implementation.

For example, one strategy “encouraged students to generate questions for the tutor to answer, which correlates with learning and can improve meta-cognitive skills. Unfortunately, AutoTutor was not capable of answering all student questions so this strategy was not feasible.” (Nye, 2014). Presumably student questions can now be answered with some reliability.

My subjective impression, at the visceral experience level, is one of repulsion: the sluggish synthesized voices and 3D faces are appalling; the scripts are condescending and unmotivated (“I am happy you have decided to join me in learning to be a better reader”); the UI is unskillfully executed. These systems are mostly developed by people in psych departments, not HCI, to be fair. But the underlying edpsych ideas seem well-grounded. Maybe an experience-centric approach could generate something interesting here.

## References

*   Graesser, A. C., Lu, S., Jackson, G. T., Mitchell, H. H., Ventura, M., Olney, A., & Louwerse, M. M. (2004). AutoTutor: A tutor with dialogue in natural language. Behavior Research Methods, Instruments, & Computers, 36(2), 180–192. <https://doi.org/10.3758/BF03195563>
*   Nye, B. D., Graesser, A. C., & Hu, X. (2014). AutoTutor and Family: A Review of 17 Years of Natural Language Tutoring. International Journal of Artificial Intelligence in Education, 24(4), 427–469. <https://doi.org/10.1007/s40593-014-0029-5>




