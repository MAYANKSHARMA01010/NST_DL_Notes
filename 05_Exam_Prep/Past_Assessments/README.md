# DL past quiz questions and solutions

All three quiz entries exposed in the [DL course contest archive](https://my.newtonschool.co/course/fj2b9gt1im6q/details?subTab=Contest&tab=course&subject=p2ldwy3iv8m9&contest-tab=quiz), checked on **11 December 2026**. The structure follows the MCA and CN assessment archives: complete questions, all options, correct-answer labels, original diagrams and explanations.

| Assessment | Test date | Questions | Files |
| --- | --- | ---: | --- |
| Contest 1, 2024 batch | 11 September 2026 | 30 | [PDF](Contest_01_2026_Quiz_Solutions.pdf) · [Markdown](Contest_01_2026_Quiz_Solutions.md) |
| Midsemester quiz | 14 October 2026 | 30 | [PDF](Mid_Sem_2026_Quiz_Solutions.pdf) · [Markdown](Mid_Sem_2026_Quiz_Solutions.md) |
| Contest 2, request-created revision entry | Detail: 27 November 2026; course list: 22 November 2026 | 1 | [PDF](Contest_02_2026_Revision_Quiz_Solutions.pdf) · [Markdown](Contest_02_2026_Revision_Quiz_Solutions.md) |
| **All three quizzes** | **61 questions, 244 options** | **61** | **[Combined PDF](All_DL_Quiz_Solutions.pdf)** |

[Quick answer key (CSV)](Answer_Key.csv) · [Structured question bank](quiz_bank.json)

## Coverage

- **Contest 1:** PyTorch tensor reductions, parameter counts, XOR, forward/backpropagation calculations, activations, loss functions, gradient descent, momentum, NAG, Adam, AdaGrad and RMSProp.
- **Midsemester:** gradient variance, batch-size calculations, regularization, dropout, normalization, initialization, CNN filters, pooling, receptive fields, VGG head compatibility, ResNet, Inception and PyTorch evaluation.
- **Contest 2 revision:** imbalanced fraud classification and precision-recall metrics. Only **one question** is exposed by this entry; it is not represented here as a complete original Contest 2 paper.

## Reading the answers

Question order, option order and platform keys are retained. **Official answer** means the platform's key; **study note** is a separately labeled clarification or correction. Worked supplements expand numerical steps and supply a missing source explanation. Personal attempt scores are omitted.

Two questions require particular care:

- **Contest 1 Q27:** the key says B, but statement (4) incorrectly describes inactivity for *some* inputs as a dead ReLU. Read literally, the question has no exactly correct listed option. The note distinguishes ordinary inactivity from persistent death across the relevant training data.
- **Midsemester Q27:** the stem prohibits skip paths while the official answer A adds an identity bypass. The literal question has no valid listed answer. The source key is preserved and the contradiction is explicit.

Other notes qualify task-dependent pooling claims, sigmoid endpoints, two-class softmax, minibatch counts, initialization and evaluation-loss averaging.

Raw question XP totals are 100, 118 and 1 respectively. The Contest 2 course card shows 2 XP and a different date from the detail page; these inconsistencies are documented rather than silently reconciled.

## Rebuild

From the repository root, in a Python environment with `reportlab`, `matplotlib`, `pillow` and `pypdf` installed:

```bash
python scripts/build_dl_quiz_pdfs.py
```

The builder reads `quiz_bank.json` and the three original diagrams in `assets/`. It regenerates the PDFs, Markdown copies and CSV key without a browser, account credentials or network access. Formula renders are temporary files under `tmp/pdfs/dl_quiz_build/`.

## Original assessment links

- [Contest 1](https://my.newtonschool.co/course/p2ldwy3iv8m9/assessment/u5y5kcztghin)
- [Midsemester quiz](https://my.newtonschool.co/course/p2ldwy3iv8m9/assessment/6lnqk2779iqg)
- [Contest 2 revision entry](https://my.newtonschool.co/course/p2ldwy3iv8m9/assessment/391x0h93ral4)

Newton School sign-in may be required to view these source reviews.
