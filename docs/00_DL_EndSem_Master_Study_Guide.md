# Deep Learning (CSA01C3302) End-Semester Master Study Guide

**Course:** Deep Learning (`CSA01C3302`) · **B.Tech CS & AI (Batch 2024, Semester V)**  
**Official References:** [Official Exam Pattern & Syllabus Summary](../05_Exam_Prep/endsem.txt) · [Exam Structure PDF](../05_Exam_Prep/Official_Syllabus/Deep%20Learning%20End-Semester%20Examination%20Structure%20%26%20Syllabus.pdf) · [Blueprint PDF](../05_Exam_Prep/Official_Syllabus/Deep_Learning_EndSem_Syllabus%20-%20Structure.pdf) · [Syllabus PDF](../05_Exam_Prep/Official_Syllabus/Deep_Learning_EndSem_Syllabus%20-%20Syllabus.pdf) · [Topic Tree PDF](../05_Exam_Prep/Official_Syllabus/Deep_Learning_EndSem_Syllabus%20-%20Topic%20Tree.pdf)

---

## 1. End-Semester Exam Format (100 Marks Total)

| Component | Marks | Duration | Structure & Rules |
| :--- | :---: | :---: | :--- |
| **Part I: System-Based Coding Examination** | **60** | 1 hr 30 min | **4 coding questions** covering forward/backprop, optimizer updates & advanced optimizers, CNN shapes & receptive fields, **Text Representation (`TF-IDF`, `CBOW`, `BoW`)**, RNN/LSTM sequence models, attention calculations, Transformer fine-tuning, transfer learning, and autoencoder losses. |
| **Part II: Written Examination — Section A** | **20** | 1 hr 30 min *(total written)* | **20 × 1 mark Objective:** 5 MCQs + 5 Match the Following + 5 Fill in the Blanks + 5 True/False. **Calculator allowed.** |
| **Part II: Written Examination — Section B** | **20** | *(shared 1 hr 30 min)* | **Conceptual & Numerical Questions:** Short analytical answers, derivations, architecture/comparison problems, coding/pseudocode. |

> **Weightage & Scope Note:** Topics taught **after the Mid-Semester Examination** carry **more weightage** than Pre-MidSem topics. Note that the updated Dec 14 [Topic Tree PDF](../05_Exam_Prep/Official_Syllabus/Deep_Learning_EndSem_Syllabus%20-%20Topic%20Tree.pdf) ends at **Autoencoders (`Bottleneck`, `latent representation`, `Sparse Autoencoders`)**, while [Blueprint PDF](../05_Exam_Prep/Official_Syllabus/Deep_Learning_EndSem_Syllabus%20-%20Structure.pdf) also lists **VAE theory basics & autoencoder losses**.

### End-Sem Prep Toolkit (`05_Exam_Prep/`)
| Resource | Purpose |
| :--- | :--- |
| [Official Pattern Summary](../05_Exam_Prep/endsem.txt) & [Official PDFs](../05_Exam_Prep/Official_Syllabus/) | Exact paper split, Section A/B breakdown, and unit/coding coverage checklist |
| [Coding Exam Practice Notebook](../05_Exam_Prep/DL_Practice_Coding_Exam.ipynb) & [Guide](../05_Exam_Prep/DL_Practice_Coding_Exam_Guide.md) | **60% Weightage Prep:** 7 exam-style PyTorch/NumPy problems (including BoW/TF-IDF/CBOW) with starter cells, assertions, and reference solutions |
| [Objective Practice Bank (PDF)](../05_Exam_Prep/DL_Practice_Objective_Bank.pdf) ([MD](../05_Exam_Prep/DL_Practice_Objective_Bank.md)) | **Section A Prep:** 25 MCQs, 4 Match sets (20 pairs), 15 Fill-in-the-blanks, 15 True/False + Answer Key |
| [Subjective & Numerical Bank (PDF)](../05_Exam_Prep/DL_Practice_Subjective_and_Numerical_Bank.pdf) ([MD](../05_Exam_Prep/DL_Practice_Subjective_and_Numerical_Bank.md)) | **Section B Prep:** 24 derivations/conceptual questions (Q1–Q24) + 18 hand-calculation numericals (N1–N18) + Step-by-step Key |
| [Past Quiz Archive](../05_Exam_Prep/Past_Assessments/README.md) | Contest 1 (30 Qs), Midsemester (30 Qs), **Contest 2 Set A & Set B (30 Qs + [Worked Solutions](../05_Exam_Prep/Past_Assessments/Contest_02_2026_Solutions.pdf))**, and Contest 2 Revision (1 Q) |

---

## 2. Suggested Study Order (Post-MidSem Priority)

1. **Unit 6 & Unit 7 — Transformers & Vision Transformers (Lectures 17–21, 24):** Master $\text{softmax}(QK^\top/\sqrt{d_k})V$, causal upper-triangular masking, Multi-Head Attention dimensions, LayerNorm vs BatchNorm, BERT vs GPT, and ViT patching ($N = HW/P^2 + 1$ `[CLS]` token).
2. **Unit 8 & AI Engineering Deployment — Autoencoders, VAEs, LoRA & Quantization (Lectures 21–25):** Focus on undercomplete/sparse/denoising AEs, VAE reparameterization ($z = \mu + \sigma \odot \varepsilon$), closed-form KL divergence, LoRA rank-$r$ trainable parameter math, knowledge distillation, and FP32 → INT8 quantization.
3. **Unit 5 — Sequence Modelling, RNNs, LSTM, GRU & NLP (Lectures 13–16):** Practice BPTT vanishing/exploding gradients, LSTM cell-state highway & gate parameter counts, GRU 3-gate reduction, BoW/TF-IDF/Word2Vec/GloVe, and Bahdanau vs Luong attention.
4. **Unit 4 — CNNs, Deep Architectures & Transfer Learning (Lectures 10–12):** Practice $(H+2P-K)/S + 1$ shape tracing, receptive field recurrence $r_l = r_{l-1} + (k_l-1)j_{l-1}$, ResNet projection shortcuts, GoogLeNet $1\times 1$ bottlenecks, Depthwise Separable Conv savings, and Transfer Learning freezing vs fine-tuning.
5. **Units 1–3 — Pre-MidSem Foundations (Lectures 1–9):** Revisit backprop chain rule, MLE → MSE/BCE, Momentum/NAG/AdaGrad/RMSProp/AdamW, Bias–Variance & Double Descent, L1/L2/Dropout/BatchNorm, and He vs Xavier init.
6. **Finish with Timed Mocks:** Solve 4 coding questions from [DL_Practice_Coding_Exam.ipynb](../05_Exam_Prep/DL_Practice_Coding_Exam.ipynb) in 90 min, then attempt the Objective & Numerical banks closed-book with a calculator.

---

## 3. Quick Unit & Resource Index

| Unit | Lectures | Core Topics | Primary Slides / Notes | Interactive Worksheets | Labs & Deep-Dive Docs |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **1. Feed-Forward NNs** | 1–4 | Perceptron, XOR, Activations, Losses, Backprop | [Lec 00](../01_Notes/Lecture_00_Orientation_Deep_Learning_Intro_and_Roadmap.pptx) · [Lec 01](../01_Notes/Lecture_01_Perceptron_to_Shallow_Networks.pdf) · [Lec 02](../01_Notes/Lecture_02_Activation_Functions_UAT_and_Network_Capacity.pptx) · [Lec 03](../01_Notes/Lecture_03_Loss_Functions.pptx) · [Lec 04](../01_Notes/Lecture_04_MLP_XOR_and_Backpropagation.pptx) | [WS 01](../02_Worksheets/Worksheet_01_From_Perceptron_to_Shallow_Networks.pdf) · [WS 02](../02_Worksheets/Worksheet_02_Activation_Function_and_Update_Rule.pdf) · [WS 03 Ext](../02_Worksheets/Worksheet_03_ReLU_Leaky_ReLU_ELU_Softmax_and_Losses_Extended.pdf) · [WS 04 HTML](../02_Worksheets/Worksheet_04_Backpropagation_Output_Layer_Interactive.html) | [Labs 00–05](../04_Notebooks) · [L1/L2 Guide](L1_and_L2_Loss_Deep_Dive_Guide.md) |
| **2. NN Optimization** | 5–6 | GD, SGD, Mini-batch, LR Sched, Momentum, NAG, AdaGrad, RMSProp, Adam, AdamW | [Lec 05](../01_Notes/Lecture_05_GD_Variants_and_Learning_Rate_Strategies.pptx) · [Lec 06](../01_Notes/Lecture_06_Advanced_Optimizers_EWMA_to_AdamW.pptx) | [WS 05](../02_Worksheets/Worksheet_05_Gradient_Descent_and_Optimization.pdf) · [WS 06 Solved](../02_Worksheets/Solved%20and%20Markdowns/Worksheet_06_Optimizers_With_Memory_Solved.pdf) · [WS 07 HTML](../02_Worksheets/Worksheet_07_Momentum_EWMA_and_NAG_Interactive.html) · [WS 08 HTML](../02_Worksheets/Worksheet_08_Adaptive_Learning_AdaGrad_RMSProp_and_Adam_Interactive.html) | [Lab 06](../04_Notebooks/Lab_06_Gradient_Descent_and_DataLoaders) · [Lab 07](../04_Notebooks/Lab_07_The_Optimizer_Zoo) · [Lab 11 Optuna](../04_Notebooks/Lab_11_Hyperparameter_Tuning_with_Optuna) |
| **3. Generalization & Reg.** | 7–9 | Bias–Variance, Double Descent, L1/L2, Dropout, BatchNorm, Early Stopping, Init | [Lec 07](../01_Notes/Lecture_07_Bias_Variance_Tradeoff.pptx) · [Lec 08](../01_Notes/Lecture_08_Regularization.pptx) | [WS 09 HTML](../02_Worksheets/Worksheet_09_Regularisation_Interactive.html) · [WS 10 Init](../02_Worksheets/Worksheet_10_Weight_Initialization_Guided.ipynb) · [Model Cap Lab](../03_HTML_Visualizations/Module_07_Generalisation_and_Model_Capacity_Interactive_Lab.html) · [Init Sheet](../03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/initialization/index.html) | [Lab 09](../04_Notebooks/Lab_09_Overfitting_Underfitting_and_Regularization) · [Lab 12](../04_Notebooks/Lab_12_Weight_Initialization) |
| **4. CNNs & Transfer Learning** | 10–12 | Conv2d, Stride/Pad/Pool, RF, LeNet, AlexNet, VGG, ResNet, Inception, MobileNet, Transfer Learning | [Lec 10](../01_Notes/Lecture_10_Convolutional_Neural_Networks.pptx) · [Lec 11](../01_Notes/Lecture_11_CNN_Architectures_AlexNet_VGG_and_ResNets.pptx) · [Lec 12](../01_Notes/Lecture_12_Advanced_CNN_Architectures_and_Applications.pptx) · [LeNet Paper](../01_Notes/Lecture_10_LeNet_5_Research_Paper.pdf) | [WS 09 CNN](../02_Worksheets/Worksheet_09_CNN_From_Pixels_to_Patterns_Interactive.html) · [WS 10 Arch](../02_Worksheets/Worksheet_10_Inside_LeNet_AlexNet_VGG16_Interactive.html) · [WS 11 ResNet](../02_Worksheets/Worksheet_11_Inception_and_ResNet_Interactive.html) · [Transfer Sheet](../03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/transfer-learning/index.html) | [Labs 13–15](../04_Notebooks/Lab_15_CNN_Architectures) · [CNN & RF Guide](CNN_and_Receptive_Fields_Deep_Dive_Guide.md) |
| **5. Sequence Modelling & NLP** | 13–16 | RNN, BPTT, LSTM, GRU, Bi-RNN, BoW/TF-IDF/Word2Vec/GloVe, Seq2Seq, Bahdanau & Luong Attention | [Lec 15 LSTM/GRU](../01_Notes/Lecture_15_Sequence_Modelling_2_LSTM_GRU.pptx) · [Lec 17 Enc-Dec](../01_Notes/Lecture_17_Encoder_Decoder_and_Attention_Mechanism.pptx) | [WS 12 LSTM/GRU](../02_Worksheets/Worksheet_12_LSTM_and_GRU_Interactive.html) · [Seq Sheet](../03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/sequence-modelling/index.html) · [Text Sheet](../03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/text-representations/index.html) · [Attention Sheet](../03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/encoder-decoder-attention/index.html) | [Lab 16 RNN](../04_Notebooks/Lab_16_RNN_and_Sequence_Modelling) · [Lab 17 LSTM](../04_Notebooks/Lab_17_LSTM_and_Language_Modelling) · [Lab 18 NLP](../04_Notebooks/Lab_18_NLP_and_Text_Preprocessing) |
| **6. Transformers** | 17–19 | Self-Attention, $\sqrt{d_k}$ scaling, MHA, Positional Encoding, LayerNorm, Causal Mask, BERT vs GPT, MLM/Next-Token | [Lec 18](../01_Notes/Lecture_18_Self_Attention_and_Transformers.pptx) · [Lec 19](../01_Notes/Lecture_19_Transformers_2_Scaling_Attention_MHA_and_Positional_Embeddings.pptx) · [Lec 20](../01_Notes/Lecture_20_Layer_Norm_and_Encoder_Architecture.pptx) · [Lec 21](../01_Notes/Lecture_21_Decoder_Architecture_and_Transformers.pptx) | [WS 13 Transformer](../02_Worksheets/Worksheet_13_The_Transformer_Interactive.html) | [Lab 19 BERT](../04_Notebooks/Lab_19_Transformers_and_BERT) |
| **7. Vision Transformers** | 20 | Image Patching, Linear Projection, `[CLS]` Token, Pos Embeddings, ViT vs CNN | [Lec 24 ViT](../01_Notes/Lecture_24_Vision_Transformers.pptx) | [Transfer Sheet](../03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/transfer-learning/index.html) | [Lab 20 ViT](../04_Notebooks/Lab_20_Autoencoders_and_ViT/Lab_20_ViT_Lab.ipynb) |
| **8. Autoencoders & VAEs** | 21–23 | Undercomplete, Sparse, Denoising, Anomaly Detection, Stochastic Enc/Dec, Reparameterization, KL Divergence | [Lec 25 AE & VAE](../01_Notes/Lecture_25_Autoencoders.pptx) | [Intro to Autoencoders (Web)](https://introduction-to-autoencoders.vercel.app/) | [Lab 20 AE](../04_Notebooks/Lab_20_Autoencoders_and_ViT/Lab_20_Autoencoders.ipynb) |
| **AI Eng.: LLM & Deployment** | 24–25 | Transformer Fine-tuning, Layer Freezing, LoRA, Instruction Tuning, Knowledge Distillation, INT8 Quantization, Edge & W&B | [Lec 21 (Fine-tuning tail)](../01_Notes/Lecture_21_Decoder_Architecture_and_Transformers.pptx) | — | [Coding Problem 6](../05_Exam_Prep/DL_Practice_Coding_Exam.ipynb) |

---

## 4. Unit-by-Unit Essential Formulas & Key Takeaways

### Unit 1: Feed-Forward Neural Networks (Lectures 1–4)
- **Perceptron & XOR:** Single perceptron computes $\hat{y} = \mathbb{I}(w^\top x + b \ge 0)$; linear boundary cannot separate XOR diagonals $(0,0),(1,1)$ from $(0,1),(1,0)$. Adding a 2-unit hidden layer solves XOR.
- **Activations:**
  - Sigmoid $\sigma(z) = \frac{1}{1+e^{-z}}$, $\sigma'(z) = \sigma(z)(1-\sigma(z)) \le 0.25$ (saturates, non-zero-centered).
  - $\tanh(z)$, derivative $1 - \tanh^2(z) \le 1$ (zero-centered, still saturates).
  - ReLU $\max(0, z)$ (no positive saturation, risk of Dying ReLU); Leaky ReLU / ELU / GELU ($x \Phi(x)$, smooth, standard in Transformers).
  - Softmax: $p_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$ (shift by $-\max(z)$ for numerical stability).
- **MLE → Loss Functions:**
  - Gaussian noise → **MSE** $\frac{1}{n}\sum(y-\hat{y})^2$; Laplace noise → **MAE** $\frac{1}{n}\sum|y-\hat{y}|$ (robust to outliers).
  - Bernoulli target → **BCE** $-[y\ln\hat{p} + (1-y)\ln(1-\hat{p})]$, logit gradient $\frac{\partial \mathcal{L}}{\partial z} = \hat{p} - y$.
  - Categorical target → **CCE** $-\sum_c y_c \ln p_c$, logit gradient $p - y_{\text{onehot}}$.
  - **Hinge Loss** (max-margin): $\max(0, 1 - y \cdot z)$ for $y \in \{-1, +1\}$.
- **Practice:** Objective Part C #1–2, #4; Subjective Q1–Q3; Numerical N1–N3; Coding Problem 1.

### Unit 2: Neural-Network Optimization (Lectures 5–6)
- **Batch vs SGD vs Mini-batch:** Exact gradient vs noisy single-sample gradient (escapes sharp minima) vs hardware-friendly mini-batch variance reduction.
- **EWMA & Momentum:** $v_t = \beta v_{t-1} + (1-\beta) g_t$ (or $v_t = \beta v_{t-1} + g_t$); **NAG** evaluates gradient at lookahead $\theta_t - \gamma v_{t-1}$.
- **Adaptive Methods:**
  - **AdaGrad:** $s_t = s_{t-1} + g_t^2$, LR decays monotonically to $0$.
  - **RMSProp:** $s_t = \rho s_{t-1} + (1-\rho)g_t^2$ fixes AdaGrad decay.
  - **Adam:** Combines first moment $m_t$ + second moment $s_t$ + bias corrections $\hat{m}_t = \frac{m_t}{1-\beta_1^t}, \hat{s}_t = \frac{s_t}{1-\beta_2^t}$.
  - **AdamW:** Decouples weight decay $\theta_{t+1} = \theta_t - \eta \left(\frac{\hat{m}_t}{\sqrt{\hat{s}_t}+\epsilon} + \lambda \theta_t\right)$.
- **Practice:** Objective Part B Set 1; Subjective Q4; Numerical N4; Coding Problem 1.

### Unit 3: Generalization, Regularization & Initialization (Lectures 7–9)
- **Bias–Variance & Double Descent:** $\text{MSE} = \text{Bias}^2 + \text{Variance} + \sigma^2$. Beyond the interpolation threshold ($N_{\text{params}} \approx N_{\text{samples}}$), over-parameterized models exhibit a second descent in test error.
- **Regularization:** L1 ($\lambda \sum |w|$, sparse weights) vs L2 ($\frac{\lambda}{2}\sum w^2$, proportional shrinkage); Inverted Dropout (scale by $\frac{1}{1-p}$ in `train()`, identity in `eval()`); Early Stopping.
- **BatchNorm:** Normalizes across batch per channel, learns $\gamma, \beta$ ($2C$ params), uses running stats in `eval()`.
- **Initialization:** Zero/Constant locks symmetry; **Xavier** $\text{Var}(W) = \frac{2}{n_{\text{in}} + n_{\text{out}}}$ (Sigmoid/Tanh); **He** $\text{Var}(W) = \frac{2}{n_{\text{in}}}$ (ReLU).
- **Practice:** Objective Part A #24–25; Subjective Q5–Q6; Numerical N5; Coding Problem 2.

### Unit 4: Convolutional Neural Networks & Transfer Learning (Lectures 10–12)
- **Output Shape:** $H_{\text{out}} = \left\lfloor \frac{H_{\text{in}} + 2P - K}{S} \right\rfloor + 1$.
- **Receptive Field:** $r_l = r_{l-1} + (k_l - 1) j_{l-1}$, $j_l = j_{l-1} \cdot s_l$ ($r_0=1, j_0=1$).
- **Parameter Counts:** Standard `Conv2d` $= (C_{\text{in}} K^2 + 1) C_{\text{out}}$ (with bias). Depthwise Separable $= K^2 C_{\text{in}} + C_{\text{in}} C_{\text{out}}$ (~$\frac{1}{9}$ of standard $3\times 3$!).
- **Architectures:** LeNet-5 → AlexNet (ReLU, Dropout, MaxPool) → VGG-16 (stacked $3\times 3$) → GoogLeNet/Inception ($1\times 1$ bottleneck + multi-scale) → ResNet ($y = F(x) + x$, solves shattered gradients & degradation) → MobileNet (depthwise separable).
- **Transfer Learning:** Freeze early/all backbone for small similar datasets; fine-tune with smaller LR when target data is large or distant; apply Data Augmentation.
- **Practice:** Objective Part A #1–6; Subjective Q7–Q11; Numerical N6–N9; Coding Problem 3.

### Unit 5: Sequence Modelling & NLP (Lectures 13–16)
- **RNN & BPTT:** $h_t = \tanh(W_{hh}h_{t-1} + W_{xh}x_t + b)$. Gradient scales as $\prod W_{hh}^\top \text{diag}(1-h_k^2)$ → vanishes or explodes (clip gradients).
- **LSTM vs GRU:** LSTM has 4 gates/blocks ($f_t, i_t, \tilde{c}_t, o_t$) and additive cell state $c_t = f_t \odot c_{t-1} + i_t \odot \tilde{c}_t$; GRU has 3 gates ($z_t, r_t, \tilde{h}_t$) and 1 state $h_t$. Bidirectional RNN concatenates forward & backward hidden states ($2H$).
- **Text Representations:** Tokenization, BoW, TF-IDF (sparse) → Word2Vec CBOW/Skip-gram & GloVe (static dense vectors; cannot disambiguate polysemy).
- **Seq2Seq & Attention:** Context bottleneck solved by attending over all encoder hidden states $h_j$:
  - **Bahdanau (Additive):** $e_{ij} = v_a^\top \tanh(W_a s_{i-1} + U_a h_j)$
  - **Luong (Multiplicative):** $e_{ij} = s_i^\top W_a h_j$ or $s_i^\top h_j$
- **Practice:** Objective Part A #7–11; Subjective Q12–Q15; Numerical N10; Coding Problem 4.

### Unit 6: Transformers (Lectures 17–19)
- **Scaled Dot-Product Self-Attention:** $\text{Attention}(Q,K,V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}} + M\right)V$, where $\sqrt{d_k}$ keeps unit variance for dot products and $M$ sets future tokens ($j > i$) to $-\infty$ in causal decoders.
- **Multi-Head Attention:** $h$ heads with $d_k = d_v = d_{\text{model}}/h$; total $4 d_{\text{model}}^2$ weight params ($W_Q, W_K, W_V, W_O$).
- **Architecture:** Sinusoidal/learned positional encoding + LayerNorm (`LN` across features per token) + Pre-LN/Post-LN residuals + FFN ($d_{\text{model}} \to d_{\text{ff}} \to d_{\text{model}}$).
- **Model Families:**
  - **Encoder-Only (BERT):** Bidirectional self-attention, Masked LM (MLM) pretraining → classification/NER/QA.
  - **Decoder-Only (GPT):** Causal masked self-attention, next-token prediction → autoregressive text generation.
  - **Encoder–Decoder (T5/BART):** Bidirectional encoder + causal decoder + cross-attention ($Q$ from decoder, $K,V$ from encoder).
- **Practice:** Objective Part A #12–15; Subjective Q16–Q19; Numerical N11–N13; Coding Problem 5.

### Unit 7: Vision Transformers (Lecture 20)
- **Patching Math:** Image $H \times W \times C$ split into $N = \frac{HW}{P^2}$ patches of flattened dimension $P^2 C$, linearly projected (equivalently via `Conv2d(C, D, kernel_size=P, stride=P)`) to $D$, prepended with learnable `[CLS]` token → sequence length $N + 1$, plus learnable $(1, N+1, D)$ positional embeddings.
- **ViT vs CNN:** CNNs bake in locality & translation equivariance (excel on small/medium data); ViTs have global receptive field from layer 1 and outperform CNNs when scaled with large pretraining datasets.
- **Practice:** Objective Part A #16–17; Subjective Q20; Numerical N14; Coding Problem 5.

### Unit 8: Autoencoders & VAEs (Lectures 21–23)
- **Autoencoders:** Self-supervised reconstruction $\hat{x} = g_\theta(f_\phi(x))$.
  - **Undercomplete:** $d_z < d_x$ bottleneck (non-linear generalization of PCA).
  - **Sparse:** Overcomplete allowed if L1 / KL sparsity constrains activations.
  - **Denoising:** Corrupt $x \to \tilde{x}$, reconstruct clean $x$ → learns data manifold; high recon error signals **anomalies**.
- **Variational Autoencoder (VAE):**
  - Encoder predicts $(\mu, \log \sigma^2)$; prior $p(z) = \mathcal{N}(0, I)$.
  - **Reparameterization Trick:** $z = \mu + \sigma \odot \varepsilon$, $\varepsilon \sim \mathcal{N}(0, I)$ keeps gradients flowing through $\mu, \sigma$.
  - **Loss (Negative ELBO):** $\mathcal{L}_{\text{VAE}} = \text{Recon}(x, \hat{x}) - \frac{1}{2}\sum_{j=1}^{d_z}\left(1 + \log\sigma_j^2 - \mu_j^2 - \sigma_j^2\right)$.
- **Practice:** Objective Part A #18–20; Subjective Q21–Q22; Numerical N15–N16; Coding Problem 6.

### AI Engineering: Deployment & LLM Basics (Topic Tree Lectures 24–25)
- **PEFT & LoRA:** Freeze $W_0 \in \mathbb{R}^{d \times k}$, train $B \in \mathbb{R}^{d \times r}, A \in \mathbb{R}^{r \times k}$ ($r \ll \min(d,k)$) so $y = W_0 x + \frac{\alpha}{r} B A x$; trainable params $= r(d+k)$; zero inference overhead when merged.
- **Instruction Tuning:** Supervised fine-tuning on `(instruction, response)` pairs to align pretrained LLMs to follow user tasks.
- **Knowledge Distillation:** Train smaller student on teacher's temperature-scaled soft targets ($T > 1$) + true labels.
- **INT8 Quantization & Edge Deployment:** Map FP32 ($4$ bytes/param) to INT8 ($1$ byte/param → $4\times$ memory reduction) via $q = \text{clamp}(\text{round}(x/S) + Z, q_{\min}, q_{\max})$. Track experiments/metrics with Weights & Biases (`wandb`).
- **Practice:** Objective Part A #21–23; Subjective Q23–Q24; Numerical N17–N18; Coding Problem 6.
