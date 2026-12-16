---
title: "Using machine learning to generate good spaced repetition prompts from explanatory text"
slug: "zBjh9jUahGSm7VpFtEjvKqT"
source_url: "https://notes.andymatuschak.org/zBjh9jUahGSm7VpFtEjvKqT"
fetched_at: "2026-12-16T10:49:41Z"
---

# Using machine learning to generate good spaced repetition prompts from explanatory text

A challenging research problem. Some notes:

*   [[zJRDpsHzhrx87XxabV5jqXg:::GPT-4 can often generate usable spaced repetition prompts for declarative knowledge from explanatory text with guidance]]
    *   [[zPZqDQquq8TAxRVqCQTkxkq:::In prompt generation, choosing reinforcement targets and writing prompts for those targets are two separate problems]]
    *   [[zH8aesAjdej6KjCrPA8cAMi:::Framing prompt generation as a filtering problem on reinforcement targets]]
    *   [[zPXE9jtKyU7AQRBmAUQrbWQ:::In prompt generation, LLMs may perform better when given prompt-writing principles]]
    *   [[zRQJZytpQme5JHS83MSboQ4:::In prompt generation, LLMs often need extra hints about what angle to reinforce]]
    *   [[zHRwF3FnuQnSUt67g9LYkww:::In prompt generation, LLMs may perform better with ample context]]
*   [[zGkLPdiEs7Qohkesq7TNiBe:::In prompt generation, LLMs lack prompt-writing patterns for complex conceptual material]]
*   Some simpler subtasks which LLMs can accomplish:
    *   [[zBcEii9Hf2Rv7vsUSB7pBoP:::GPT-3 can generate shallow variations of spaced repetition prompt questions]]
    *   [[zD2WjXZBgbYhQambBLt1N1t:::GPT-3 can transform cloze deletion prompts into question-answer prompts]]
    *   [[zJ7PMGzjcgBUoPjLUHBF9jn:::GPT-4 can probably estimate whether two flashcards are functionally equivalent]]
    *   [[zK9Y15pCnRMLoxUahLCzdyc:::GPT-4 can probably estimate whether one prompt will spoil retrieval of another]]
*   [[zAetJawFYvTkJHubeyCbevq:::A dataset of expert-written prompts would help development of prompt generation systems]]

## Other attempts

*   <http://autonki.com> from Sunny Chen at [[zWBf9to9Ye3jBWqybfU1Q5w:::OpenAI]]
*   Polar and [[Sana Labs]] use the OpenAI GPT-3 API
    *   [[Sana Labs]] [fine-tunes](https://openai.com/blog/improving-language-model-behavior/) GPT-3 using known-good content/question/answer data
*   [[zMyVLkT2M9DUrRLhvx7Lf28:::Ozzie Kirkby]] did some experiments with [iarfmoose/t5-base-question-generator · Hugging Face](https://huggingface.co/iarfmoose/t5-base-question-generator), which is a fine-tuned [T5](https://ai.googleblog.com/2020/02/exploring-transfer-learning-with-t5.html) model.
*   [[zJAsDX559bChJj1P2U2kPca:::Aithal et al. - 2021 - Automatic question-answer pairs generation and question similarity mechanism in question answering system]] use ProphetNet (fine-tuned on SQuAD) to generate questions from passages and BERT to answer those questions
*   Steuer, T., Filighera, A., Meuser, T., & Rensing, C. (2021). I Do Not Understand What I Cannot Define: Automatic Question Generation With Pedagogically-Driven Content Selection. ArXiv.
    *   a BERT-based model with a separate content selection mechanism
    *   helpful bibliography
*   <https://www.r-bloggers.com/2024/01/comparing-gpt-4-3-5-and-some-offline-local-llms-at-the-task-of-generating-flashcards-for-spaced-repetition-e-g-anki/>
    *   Simplistic prompt design but some methodical evaluation design
        ## Reading queue
*   A systematic review: Kurdi, G., Leo, J., Parsia, B., Sattler, U., & Al-Emari, S. (2020). A Systematic Review of Automatic Question Generation for Educational Purposes. International Journal of Artificial Intelligence in Education, 30(1), 121–204. <https://doi.org/10.1007/s40593-019-00186-y>

## Graveyard

*   [[Log: experimenting with GPT-3 to generate spaced repetition prompts]]




