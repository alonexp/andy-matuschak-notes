---
title: "Fukumoto - 2018 - SilentVoice"
slug: "zP3rFsKCXqB5FKmnaEDm8Jb"
source_url: "https://notes.andymatuschak.org/zP3rFsKCXqB5FKmnaEDm8Jb"
fetched_at: "2026-12-16T10:55:42Z"
---

# Fukumoto - 2018 - SilentVoice

```yaml
referenceArchiveUUID: "5db7c46c-2cf3-44f0-8c7d-938bb3094b3b"
fullTitle: "SilentVoice: Unnoticeable Voice Input by Ingressive Speech"
authors: ["Masaaki Fukumoto"]
```

An approach to [[zFNrLkCqVyTK22wRfDKDsqy:::Silent speech interface]] using a modified microphone held to the lips and an “ingressive” whisper—i.e. articulation while breathing in.

> The proposed “ingressive speech” method enables ==placement of a microphone very close to the front of the mouth== without suffering from pop-noise, capturing very soft speech sounds with a good S/N ratio. It realizes ==ultra-small (less than 39dB(A)) voice leakage==, allowing us to use voice input without annoying surrounding people in public and mobile situations as well as offices and homes. By measuring airflow direction, SilentVoice can easily be separated from normal utterances with 98.8% accuracy; no activation words are needed. It can be used for voice-activated systems with a specially trained voice recognizer; ==evaluation results yield word error rates (WERs) of 1.8% (speaker-dependent condition), and 7.0% (speaker-independent condition) with a limited dictionary of 85 command sentences==. A whisper-like natural voice can also be used for real-time voice communication.

Implemented using simple hardware: a small noise-canceling microphone ([Knowles WP-23501-000](https://www.mouser.com/ProductDetail/Knowles/WP-23501-000?qs=3unH%2FDqlvl9XibLEgBn16w%3D%3D)) is mounted in a (3d-printed?) 18x63mm “shielding plate” (which reduces leaked sound and blocks nasal airflow) with a pop-filter sheet. And straightforward software: the Bing Speech API ([custom model](https://docs.microsoft.com/en-us/azure/cognitive-services/speech-service/custom-speech-overview)). It’s something I’m pretty sure I could reproduce, with effort.

![](BearImages/B28EE4B2-EE4F-4E10-84A9-FE2751179378/815E1ADA-D0CB-4DF7-A4FC-2FC94ED6FF0E.png)

The system requires speaker-specific adaptation for good dictation performance: 
![](BearImages/B28EE4B2-EE4F-4E10-84A9-FE2751179378/E8F3EE97-F8AF-4B92-AA84-3FAD36E948F8.png)

For comparison, here are error rates of popular consumer transcription models (n.b. on a different data set, so not directly comparable):
![](BearImages/B28EE4B2-EE4F-4E10-84A9-FE2751179378/pnas.1915768117fig01.jpeg.webp)
… from Koenecke, A., Nam, A., Lake, E., Nudell, J., Quartey, M., Mengesha, Z., Toups, C., Rickford, J. R., Jurafsky, D., & Goel, S. (2020). Racial disparities in automated speech recognition. Proceedings of the National Academy of Sciences, 117(14), 7684–7689. <https://doi.org/10.1073/pnas.1915768117>




