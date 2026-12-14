# DL past quiz questions and solutions

All three quiz entries exposed in the [DL course contest archive](https://my.newtonschool.co/course/fj2b9gt1im6q/details?subTab=Contest&tab=course&subject=p2ldwy3iv8m9&contest-tab=quiz), checked on **11 December 2026**. The structure follows the MCA and CN assessment archives: complete questions, all options, correct-answer labels, original diagrams and explanations.

| Assessment | Test date | Questions | Files |
| --- | --- | ---: | --- |
| Contest 1, 2024 batch | 11 September 2026 | 30 | [PDF](Contest_01_2026_Quiz_Solutions.pdf) |
| Midsemester quiz | 14 October 2026 | 30 | [PDF](Mid_Sem_2026_Quiz_Solutions.pdf) |
| Contest 2, 2024 batch (Set A & Set B) | — | 30 | [Set A](Contest_02_2026_Set_A.pdf) · [Set B](Contest_02_2026_Set_B.pdf) · [Worked Solutions PDF](Contest_02_2026_Solutions.pdf) |
| Contest 2, request-created revision entry | Detail: 27 November 2026; course list: 22 November 2026 | 1 | [PDF](Contest_02_2026_Revision_Quiz_Solutions.pdf) |


## Coverage

- **Contest 1:** PyTorch tensor reductions, parameter counts, XOR, forward/backpropagation calculations, activations, loss functions, gradient descent, momentum, NAG, Adam, AdaGrad and RMSProp.
- **Midsemester:** gradient variance, batch-size calculations, regularization, dropout, normalization, initialization, CNN filters, pooling, receptive fields, VGG head compatibility, ResNet, Inception and PyTorch evaluation.
- **Contest 2 (Set A & Set B):** Complete 30-MCQ / 60-mark paper covering pretrained networks, fixed feature extraction, parameter counting, data augmentation invariance (6 vs. 9) & leakage, Vision Transformer motivation over local convs, RNN weight sharing & BPTT vanishing gradients, LSTM forget gate & cell-state numericals ($0.99^{100}$), GRU vs. LSTM & causal streaming, tokenization, BoW, TF-IDF, word embeddings & CBOW, Encoder–Decoder bottleneck, and Bahdanau vs. Luong attention (Set A and Set B contain the same 30 questions in permuted order with shuffled options).
- **Contest 2 revision:** imbalanced fraud classification and precision-recall metrics. Only **one question** is exposed by this LMS entry; it complements the full Contest 2 Set A/B papers above.

## Reading the answers

Question order, option order and platform keys are retained. **Official answer** means the platform's key; **study note** is a separately labeled clarification or correction. Worked supplements expand numerical steps and supply a missing source explanation. Personal attempt scores are omitted.

Two questions require particular care:

- **Contest 1 Q27:** the key says B, but statement (4) incorrectly describes inactivity for *some* inputs as a dead ReLU. Read literally, the question has no exactly correct listed option. The note distinguishes ordinary inactivity from persistent death across the relevant training data.
- **Midsemester Q27:** the stem prohibits skip paths while the official answer A adds an identity bypass. The literal question has no valid listed answer. The source key is preserved and the contradiction is explicit.

Other notes qualify task-dependent pooling claims, sigmoid endpoints, two-class softmax, minibatch counts, initialization and evaluation-loss averaging.

Raw question XP totals are 100, 118 and 1 respectively. The Contest 2 course card shows 2 XP and a different date from the detail page; these inconsistencies are documented rather than silently reconciled.

## Original assessment links

- [Contest 1](https://my.newtonschool.co/course/p2ldwy3iv8m9/assessment/u5y5kcztghin)
- [Midsemester quiz](https://my.newtonschool.co/course/p2ldwy3iv8m9/assessment/6lnqk2779iqg)
- [Contest 2 revision entry](https://my.newtonschool.co/course/p2ldwy3iv8m9/assessment/391x0h93ral4)

Newton School sign-in may be required to view these source reviews.
