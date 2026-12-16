---
title: "Receiver operating characteristic curve"
slug: "zXtWVgGot7uQnTn2Ky8FnRm"
source_url: "https://notes.andymatuschak.org/zXtWVgGot7uQnTn2Ky8FnRm"
fetched_at: "2026-12-16T11:00:17Z"
---

# Receiver operating characteristic curve

The receiver operating characteristic curve (often ROC curve) is often used to evaluate classification models in machine learning. It plots false positive rate against true positive rate for various thresholds of the classifier’s output.

The area under this curve (AUC) can be used to compare the performance of different classifiers in a scale-independent way. An ideal classifier would have AUC = 1, and a coin-flip classifier would have AUC = 0.5. This loses information, though, e.g. about the specific tradeoffs between specificity and sensitivity, so one must be careful in making these types of comparisons.

![](BearImages/FA2344C6-E3D2-4C4A-89EA-DC45323EB190/Roccurves.png)
![](BearImages/FA2344C6-E3D2-4C4A-89EA-DC45323EB190/505A1B78-C2AC-48E8-BD97-4ACC36A01E6C.png)
[Figures from Wikipedia](https://en.wikipedia.org/wiki/Receiver_operating_characteristic)

---

Q. What’s the area under the ROC curve for a perfect classifier?
A. 1\. [☉](orbit://task/T3g2QlniV9aL-LwPmVqzzA)

Q. What’s the area under the ROC curve for a coin-flip classifier?
A. 0.5. [☉](orbit://task/asGOLQA6Xwai15yylWHk8g)

Q. What’s the area under the ROC curve for an anti-oracle classifier?
A. 0\. [☉](orbit://task/dPlyq7fcXSug-OMvY0X_Bg)

Q. What’s the danger of using receiver operating curves to interpret models which produce probabilities?
A. ROC curves are scale-independent, so they can’t judge absolute probability estimates. [☉](orbit://task/tT_jk6h-WW-iIAA8Z8dJ2w)

Q. Broadly speaking, given test data for a classifier, how do you produce an ROC curve?
A. Interpret the output as classifications according to various thresholds; for each calculate the true positive rate and false positive rate; plot the result. [☉](orbit://task/aZ6alabaUJeHVj3DkdaWaw)

Q. What’s on the X axis of the ROC curve?
A. The false positive rate. [☉](orbit://task/qF7qnywjXr2DTMsnzQoRJQ)

Q. What’s on the Y axis of the ROC curve?
A. The true positive rate. [☉](orbit://task/MjwcSTUjVeWBhz5Dz4O1JA)

Q. How do you compute a false positive rate from samples?
A. FP / (FP + TN) [☉](orbit://task/C2TsyUHaReCckrQmuDv9ZQ)




