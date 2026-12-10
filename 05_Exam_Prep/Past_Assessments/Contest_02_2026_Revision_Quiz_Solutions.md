# DL | Contest 2 | Revision Quiz

Test date: 27 November 2026 (assessment detail)  
Questions: 1 | Raw question XP total: 1  
Archived: 11 December 2026

[Original assessment](https://my.newtonschool.co/course/p2ldwy3iv8m9/assessment/391x0h93ral4) · [PDF](Contest_02_2026_Revision_Quiz_Solutions.pdf)

Question and option order are preserved. **Official answer** records the platform key. **Study note** gives a separate clarification or correction. Personal attempt scores are omitted.

Only one question is exposed in this request-created revision entry. The course card says 22 November 2026 / 2 XP, while assessment detail says 27 November 2026 / 1 raw question XP.

## Quick answer key

| Question | Official answer | Topic |
| --- | --- | --- |
| [Q1](#question-1) | B | Imbalanced classification metrics |

<a id="question-1"></a>

## Question 1

**Imbalanced classification metrics · 1 raw XP**

A fraud detection dataset has 98% legitimate and 2% fraudulent transactions. Which metric is most appropriate to evaluate the classifier, and why?

**A.** Accuracy, because it is the most commonly used metric

**B.** Precision-Recall AUC (or F1-score), because accuracy is misleading when classes are highly imbalanced and we care about correctly identifying the minority (fraud) class

**C.** Mean Squared Error, since it penalizes misclassification

**D.** R-squared, since it measures goodness of fit

**Official answer: B**

**Source explanation:**

With 98% negatives, a trivial always-predict-legitimate model achieves 98% accuracy while catching zero fraud. Precision-Recall AUC or F1-score focus on the positive (minority) class performance, better reflecting real-world usefulness for imbalanced problems.

> **Study note:** The archive contains only this one exposed revision question. The course list dates the entry 22 November 2026, but the assessment detail shows 27 November 2026. Its question has a raw 1 XP denominator while the list shows 2 XP. PR-AUC summarizes precision/recall over thresholds; F1 evaluates one chosen threshold. Use the fraud class as the positive class and consider error costs when choosing that threshold.
