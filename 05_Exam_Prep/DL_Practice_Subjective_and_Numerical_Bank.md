# Deep Learning End-Semester Subjective & Numerical Question Bank

**Course:** Deep Learning (`CSA01C3302`) · **Written Exam Section B Format (20 Marks, Calculator Allowed)**
*24 Conceptual & Derivation Questions (Q1–Q24) · 18 Numerical Problems (N1–N18) · Complete Step-by-Step Answer Key*
*(Weighted toward Post-MidSem Units 4–8 & AI Engineering Deployment, with complete Pre-MidSem Units 1–3 coverage.)*

---

## How to Use This Bank
1. Attempt **N1–N18** closed-book with a scientific calculator; round only final answers to 4 decimal places unless stated otherwise.
2. For **Q1–Q24**, structure answers in 3–5 crisp points: **Definition / Formula → Mechanism / Proof → Practical Tradeoff / Example**.
3. Check your work against the **Step-by-Step Answer Key** at the bottom.

---

## Part I: Conceptual & Derivation Questions (Q1–Q24)

### Unit 1–3: Foundations, Optimization & Regularization (Pre-MidSem)
- **Q1 (XOR & Universal Approximation):** Explain mathematically why a single perceptron cannot solve XOR, how a 2-layer MLP with ReLU or Sigmoid solves it geometrically, and contrast what the Universal Approximation Theorem guarantees versus depth-vs-width efficiency.
- **Q2 (MLE to Loss Functions):** Derive why maximizing Gaussian conditional log-likelihood yields MSE loss, and why maximizing Bernoulli conditional log-likelihood yields Binary Cross-Entropy (BCE). State when MAE is preferred over MSE.
- **Q3 (Vanishing vs. Exploding Gradients):** Trace gradient flow through an $L$-layer deep network via the chain rule. Explain how Sigmoid saturation ($\sigma'(z) \le 0.25$) causes vanishing gradients, and how ReLU + He initialization + Residual connections mitigate it.
- **Q4 (Optimizer Evolution):** Compare SGD, SGD with Momentum, NAG, AdaGrad, RMSProp, Adam, and AdamW. Specifically explain: (a) why raw SGD oscillates in ill-conditioned ravines, (b) why AdaGrad's learning rate stalls, and (c) why AdamW decouples weight decay from adaptive gradient scaling.
- **Q5 (Bias–Variance & Double Descent):** Sketch and explain the classical U-shaped bias–variance tradeoff curve vs. the modern Double Descent curve across the under-parameterized, interpolation threshold, and over-parameterized regimes.
- **Q6 (L1 vs. L2, Dropout, BatchNorm):**
  - (a) Explain geometrically and via gradient updates why L1 induces exact weight sparsity while L2 shrinks weights proportionally.
  - (b) Explain inverted dropout during training vs. inference, and BatchNorm's train (`batch stats`) vs. eval (`running stats`) behavior.

### Unit 4: Convolutional Neural Networks (Post-MidSem)
- **Q7 (Why CNNs over MLPs for Images):** Explain parameter sharing, spatial locality, and translation equivariance vs. pooling translation invariance.
- **Q8 (VGG $3\times 3$ Factorization & $1\times 1$ Bottlenecks):** Explain why VGG stacks $3\times 3$ kernels instead of using single $5\times 5$ or $7\times 7$ kernels, and why GoogLeNet/ResNet bottlenecks insert $1\times 1$ convolutions before $3\times 3$ / $5\times 5$ convolutions.
- **Q9 (Shattered Gradients & Residual Learning):** Contrast vanishing gradients with *shattered gradients* in deep plain networks, and prove using $y = F(x) + x$ how ResNet preserves an unimpeded gradient path $\frac{\partial \mathcal{L}}{\partial x} = \frac{\partial \mathcal{L}}{\partial y}\left(1 + \frac{\partial F}{\partial x}\right)$.
- **Q10 (Depthwise Separable Convolutions):** Break down a standard convolution into Depthwise + Pointwise stages and explain why MobileNet achieves ~8–9$\times$ compute/parameter reduction for $3\times 3$ kernels.
- **Q11 (Transfer Learning Strategies):** Contrast **feature extraction** (frozen backbone) vs. **fine-tuning** (unfreezing top/all blocks with lower LR) across four scenarios defined by dataset size (small vs. large) and domain similarity (similar vs. distant from ImageNet).

### Unit 5: Sequence Modelling, RNNs, NLP & Attention (Post-MidSem)
- **Q12 (RNN Unrolling & BPTT):** Explain RNN weight sharing across time, write the forward recurrence $h_t = \tanh(W_{hh}h_{t-1} + W_{xh}x_t + b)$, and derive why BPTT suffers from exponential decay/growth in $\prod_{k} W_{hh}^\top \text{diag}(1 - h_k^2)$.
- **Q13 (LSTM vs. GRU):** Draw/write the equations for LSTM's three gates ($f_t, i_t, o_t$) and cell state $c_t$, explain how $c_t = f_t \odot c_{t-1} + i_t \odot \tilde{c}_t$ fixes vanishing gradients, and contrast GRU's update/reset gates ($z_t, r_t$).
- **Q14 (Static vs. Contextual Text Representations):** Compare BoW, TF-IDF, Word2Vec (CBOW/Skip-gram), GloVe, and Transformer contextual embeddings on sparsity, word order, out-of-vocabulary handling, and polysemy.
- **Q15 (Encoder–Decoder Bottleneck & Attention):** Explain why fixed-vector Seq2Seq fails on long sentences, and contrast **Bahdanau (additive)** vs. **Luong (multiplicative)** attention alignment scoring and context vector computation.

### Unit 6: Transformers (Post-MidSem)
- **Q16 (Scaled Dot-Product Self-Attention):** Write the full equation $\text{Attention}(Q,K,V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$. Prove mathematically why $\text{Var}(q^\top k) = d_k$ for independent unit-variance entries, justifying the $\frac{1}{\sqrt{d_k}}$ scaling factor.
- **Q17 (Multi-Head Attention & Positional Encoding):** Explain why Multi-Head Attention projects $Q, K, V$ into $h$ subspaces instead of using a single big attention head, and explain why positional encodings (sinusoidal or learned) are essential.
- **Q18 (LayerNorm vs. BatchNorm in Transformers):** Explain why Transformers use LayerNorm (normalizing across features per token) rather than BatchNorm, and contrast **Pre-LN** vs. **Post-LN** residual blocks for training stability.
- **Q19 (Cross-Attention, Causal Masking & Model Families):** Compare **Encoder-Only (BERT)**, **Decoder-Only (GPT)**, and **Encoder–Decoder (T5/Original Transformer)** across attention masks, pretraining objectives (MLM vs. Next-Token Prediction), and primary use cases.

### Unit 7: Vision Transformers (Post-MidSem)
- **Q20 (ViT Pipeline & CNN Comparison):** Trace an image $X \in \mathbb{R}^{H\times W\times C}$ step-by-step through a Vision Transformer (patching, linear projection, `[CLS]` token, 1D positional embedding, Transformer encoder, MLP head). Compare ViT vs. CNN on inductive bias, receptive field growth, and data scaling.

### Unit 8: Autoencoders & VAEs (Post-MidSem)
- **Q21 (Autoencoder Variants):** Compare Undercomplete, Overcomplete, Sparse (L1 / KL sparsity), and Denoising Autoencoders, explaining how each prevents learning a trivial identity mapping and enables manifold learning / anomaly detection.
- **Q22 (Why Deterministic AEs Fail at Generation & How VAEs Fix It):** Explain latent-space "holes" in standard autoencoders, derive the VAE loss $\mathcal{L}_{\text{VAE}} = \text{Recon}(x, \hat{x}) + D_{\text{KL}}(q_\phi(z|x)\,\|\,p(z))$, and explain the **Reparameterization Trick** ($z = \mu + \sigma \odot \varepsilon$).

### AI Engineering: Deployment & LLM Basics (Topic Tree Lectures 24–25)
- **Q23 (PEFT & LoRA):** Explain why full fine-tuning of billion-parameter LLMs is memory-prohibitive (weights + gradients + AdamW states), and explain how **LoRA** freezes $W_0$ and learns $\Delta W = \frac{\alpha}{r} B A$ with zero inference latency overhead after weight merging ($W_{\text{merged}} = W_0 + \frac{\alpha}{r}BA$).
- **Q24 (Knowledge Distillation & INT8 Quantization):** Explain teacher–student Knowledge Distillation with temperature-scaled soft targets ($p_i = \frac{\exp(z_i/T)}{\sum_j \exp(z_j/T)}$), and explain affine/symmetric INT8 quantization ($q = \text{round}(x/S) + Z$) along with edge deployment tradeoffs.

---

## Part II: Numerical Problems (N1–N18 — Calculator Ready)

### N1. Forward Pass & Backpropagation Step
Consider a 1-hidden-layer network with 1 input $x = 2.0$, 1 hidden neuron with ReLU ($w_1 = 0.5, b_1 = 0.2$), and 1 output neuron with identity activation ($w_2 = 1.5, b_2 = -0.1$). Target is $y = 3.0$ and loss is $\mathcal{L} = \frac{1}{2}(\hat{y} - y)^2$.
1. Compute $z_1, a_1, \hat{y}, \mathcal{L}$.
2. Compute $\frac{\partial \mathcal{L}}{\partial w_2}$, $\frac{\partial \mathcal{L}}{\partial b_2}$, $\frac{\partial \mathcal{L}}{\partial w_1}$, and $\frac{\partial \mathcal{L}}{\partial b_1}$.
3. Perform one SGD update with $\eta = 0.1$ for $w_1$ and $w_2$.

### N2. Binary Cross-Entropy & Sigmoid Gradient
A binary classifier outputs logit $z = 1.2$ for true label $y = 0$.
1. Compute $\hat{p} = \sigma(z) = \frac{1}{1 + e^{-z}}$.
2. Compute BCE loss $\mathcal{L} = -[y \ln \hat{p} + (1 - y)\ln(1 - \hat{p})]$.
3. Compute the exact gradient $\frac{\partial \mathcal{L}}{\partial z}$.

### N3. Softmax & Categorical Cross-Entropy
A 3-class classifier produces raw logits $z = [2.0, 1.0, 0.0]$ for true class $y = 1$ (0-indexed: class index 1, logit $1.0$).
1. Compute the Softmax probability vector $p$.
2. Compute Categorical Cross-Entropy loss $\mathcal{L} = -\ln(p_1)$.
3. Compute the gradient vector $\frac{\partial \mathcal{L}}{\partial z} = p - y_{\text{onehot}}$.

### N4. Optimizer Steps (Momentum vs. NAG vs. Adam)
Suppose parameter $\theta_0 = 2.0$, loss gradient $g_1 = \nabla \mathcal{L}(\theta_0) = 4.0$, learning rate $\eta = 0.1$, and initial moments $v_0 = 0, m_0 = 0, s_0 = 0$.
1. **SGD with Momentum** ($\beta = 0.9$, $v_1 = \beta v_0 + g_1$, $\theta_1 = \theta_0 - \eta v_1$): compute $\theta_1$.
2. **Adam** ($\beta_1 = 0.9, \beta_2 = 0.999, \epsilon = 10^{-8}$): compute $m_1, s_1$, bias-corrected $\hat{m}_1, \hat{s}_1$, and $\theta_1$ at step $t=1$.

### N5. Weight Initialization Variance (Xavier vs. He)
A linear layer maps $n_{\text{in}} = 512$ inputs to $n_{\text{out}} = 256$ outputs.
1. Compute the weight variance $\text{Var}(W)$ and standard deviation $\sigma$ under:
   - (a) **He (Kaiming) Normal** for ReLU ($\text{Var}(W) = \frac{2}{n_{\text{in}}}$)
   - (b) **Xavier (Glorot) Normal** ($\text{Var}(W) = \frac{2}{n_{\text{in}} + n_{\text{out}}}$)
2. Compute the half-width $a$ of **He Uniform** $U(-a, a)$ where $\text{Var}(U(-a,a)) = \frac{a^2}{3}$.

### N6. Conv2d Output Shape & Parameter Count
Trace an RGB image tensor of shape $(B=1, C=3, H=64, W=64)$ through:
- Layer 1: `Conv2d(3, 16, kernel_size=5, stride=1, padding=2, bias=True)`
- Layer 2: `MaxPool2d(kernel_size=2, stride=2)`
- Layer 3: `Conv2d(16, 32, kernel_size=3, stride=2, padding=1, bias=False)` + `BatchNorm2d(32)`
- Layer 4: `Flatten` → `Linear(?, 10, bias=True)`
Compute:
1. The exact output tensor shape after every layer.
2. The total number of learnable parameters in Layers 1, 2, 3 (Conv + BN), and 4.

### N7. Receptive Field Calculation
Consider a 3-layer CNN (all layers `padding=1`):
- Layer 1: $3\times 3$ Conv, stride $s_1 = 1$
- Layer 2: $2\times 2$ MaxPool, stride $s_2 = 2$
- Layer 3: $3\times 3$ Conv, stride $s_3 = 1$
- Layer 4: $3\times 3$ Conv, stride $s_4 = 2$
Using $r_0 = 1, j_0 = 1$, $r_l = r_{l-1} + (k_l - 1)j_{l-1}$, and $j_l = j_{l-1} \cdot s_l$, compute $(r_l, j_l)$ at each layer $l=1,2,3,4$.

### N8. Standard Conv vs. Depthwise Separable Conv Savings
Compare a standard $3 \times 3$ convolution with $C_{\text{in}} = 64$, $C_{\text{out}} = 128$ (no bias) on a $28 \times 28$ feature map against a **Depthwise Separable Convolution** ($3\times 3$ depthwise + $1\times 1$ pointwise, no bias):
1. Total parameters for Standard Conv vs. Depthwise Separable Conv.
2. Total Multiply–Accumulate operations (MACs) for each, and the exact percentage reduction.

### N9. ResNet Block Parameter Count & Inception $1\times 1$ Bottleneck
1. How many parameters are in a ResNet Bottleneck block taking $256$ channels → $1\times 1$ (`64`) → $3\times 3$ (`64`, `p=1`) → $1\times 1$ (`256`) (no bias on convs, with `BatchNorm2d` after each conv)?
2. Compare the MACs per spatial pixel of a direct $5\times 5$ conv (`192 → 32`) vs. a GoogLeNet bottleneck ($1\times 1$: `192 → 16`, then $5\times 5$: `16 → 32`, no bias).

### N10. RNN, LSTM & GRU Parameter Count
A sequence model has input embedding dimension $D = 64$ and hidden dimension $H = 128$. Compute the total learnable parameters for a single unidirectional layer (with 1 bias vector of size $H$ per weight matrix — i.e., standard mathematical formulation, AND also state PyTorch `nn.LSTM` convention with dual `b_ih + b_hh` biases):
1. Vanilla RNN (`tanh`)
2. GRU
3. LSTM
4. Bidirectional 1-layer LSTM (mathematical vs. PyTorch convention).

### N11. Scaled Dot-Product Self-Attention By Hand
Given $d_k = 4$, sequence length $N = 2$, and:
$$Q = \begin{bmatrix} 1 & 0 & 1 & 0 \\ 0 & 2 & 0 & 1 \end{bmatrix}, \quad K = \begin{bmatrix} 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \end{bmatrix}, \quad V = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$$
1. Compute the unscaled score matrix $QK^\top$.
2. Scale by $\frac{1}{\sqrt{d_k}} = \frac{1}{2}$ and compute the attention weights matrix $A = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)$ row-wise.
3. Compute the final output matrix $Z = A V$.

### N12. Causal Masking in Decoder Self-Attention
Using the same scaled scores $S = \frac{QK^\top}{\sqrt{d_k}}$ from **N11**, apply a **causal upper-triangular mask** ($-\infty$ for $j > i$), compute the causal attention weights $A_{\text{causal}}$, and compute $Z_{\text{causal}} = A_{\text{causal}} V$.

### N13. Multi-Head Attention Parameter Count & Memory
A Transformer block uses $d_{\text{model}} = 512$, $h = 8$ heads, feed-forward inner dimension $d_{\text{ff}} = 2048$, and sequence length $N = 1024$.
1. What are $d_k$ and $d_v$ per head?
2. How many parameters are in one Multi-Head Attention sublayer ($W_Q, W_K, W_V, W_O$ with bias) and one Position-wise FFN sublayer ($W_1, W_2$ with bias)?
3. How many elements are in a single attention score matrix across all $h=8$ heads for batch size $B=4$?

### N14. Vision Transformer (ViT) Token & Parameter Math
An input image of size $224 \times 224 \times 3$ is processed by ViT-Base with patch size $P = 16$, embedding dimension $D = 768$, and $1000$ output classes.
1. Compute the number of image patches $N$ and total token sequence length $L$ entering the Transformer encoder (including `[CLS]`).
2. Compute the flattened dimension of each raw patch, the parameter count of the linear patch projection (with bias), and the shape + parameter count of the learnable positional embedding matrix.

### N15. Undercomplete Autoencoder Compression & Bottleneck
An autoencoder compresses $28 \times 28$ grayscale images ($784$-dim) through `784 → 256 → 32 → 256 → 784` (all linear layers with bias).
1. Compute the **compression ratio** at the bottleneck.
2. Compute the **total trainable parameters** in the encoder and decoder.

### N16. Variational Autoencoder (VAE) Reparameterization & KL Divergence
A VAE encoder maps input $x$ to a 2D latent distribution with $\mu = [1.0, -0.5]$ and log-variance $\log(\sigma^2) = [0.0, \ln(0.25)]$.
1. Compute $\sigma = \exp\!\left(\frac{1}{2}\log(\sigma^2)\right)$.
2. Given standard normal noise sample $\varepsilon = [0.4, -0.8]$, compute the sampled latent vector $z$ via the reparameterization trick.
3. Compute the exact KL divergence $D_{\text{KL}}(q(z|x)\,\|\,\mathcal{N}(0,I)) = -\frac{1}{2}\sum_{j=1}^2 \left(1 + \log(\sigma_j^2) - \mu_j^2 - \sigma_j^2\right)$.

### N17. LoRA Parameter Reduction
A Transformer layer has $4$ attention projection matrices ($W_Q, W_K, W_V, W_O \in \mathbb{R}^{4096 \times 4096}$) and $2$ FFN matrices ($W_{\text{up}} \in \mathbb{R}^{4096 \times 11008}$, $W_{\text{down}} \in \mathbb{R}^{11008 \times 4096}$). Suppose you freeze all weights and apply LoRA with rank $r = 16$ to **$W_Q$ and $W_V$ only** across $32$ layers.
1. Compute the total frozen parameters per layer and across $32$ layers (just those 6 matrices).
2. Compute the total trainable LoRA parameters across all $32$ layers, and the percentage of parameters trained.

### N18. INT8 Quantization Math & Memory Footprint
1. A 7B-parameter LLM ($7 \times 10^9$ parameters) is stored in FP32, FP16, and INT8. Compute the raw weight memory in GB ($1\text{ GB} = 10^9$ bytes; also note GiB if desired).
2. Given a weight tensor $x \in [-0.6, 1.4]$, compute the asymmetric UINT8 scale $S$ and zero-point $Z$ for range $[q_{\min}, q_{\max}] = [0, 255]$, and quantize $x = 0.2$.

---

## Step-by-Step Answer Key

### Key for Conceptual Questions (Q1–Q24)
- **Q1:** Single perceptron forms one hyperplane $w^\top x + b = 0$; XOR points $(0,0),(1,1)$ vs $(0,1),(1,0)$ lie on opposite diagonals and are not linearly separable. A hidden layer with 2 neurons creates two linear boundaries (e.g., OR and NAND), and the output layer takes their AND. UAT proves a single wide hidden layer can approximate any continuous function on a compact set, but may require exponentially many neurons compared to a deeper compositional hierarchy.
- **Q2:** Gaussian $p(y|x) = \mathcal{N}(y; \hat{y}, \sigma^2) \implies -\log p(y|x) \propto \frac{1}{2\sigma^2}(y - \hat{y})^2$ (MSE). Bernoulli $p(y|x) = \hat{p}^y(1-\hat{p})^{1-y} \implies -\log p(y|x) = -[y\ln\hat{p}+(1-y)\ln(1-\hat{p})]$ (BCE). MAE is preferred when outliers are present because its gradient magnitude is constant ($\pm 1$), whereas MSE gradients scale linearly with error and over-penalize outliers.
- **Q3:** By chain rule, $\frac{\partial \mathcal{L}}{\partial W_1} = \frac{\partial \mathcal{L}}{\partial a_L} \prod_{k=2}^L \text{diag}(f'(z_k)) W_k^\top \dots$. Since $\max_z \sigma'(z) = 0.25$, multiplying $L$ factors $<1$ shrinks gradients exponentially toward $0$ (or explodes if singular values of $W_k$ are $>1$). ReLU has derivative $1$ on positive pre-activations; He init preserves variance; residual shortcuts add $+1$ to the Jacobian.
- **Q4:** (a) High curvature along steep walls vs. flat valley causes plain SGD to bounce across walls; Momentum averages gradients via EWMA to cancel oscillations and accelerate along the valley. (b) AdaGrad accumulates $\sum g_t^2$ forever in the denominator, driving effective LR to $0$. (c) In standard L2+Adam, the $L_2$ weight gradient gets divided by $\sqrt{\hat{v}_t}$, weakening regularization on large-gradient weights; AdamW applies weight decay $\lambda \theta_t$ directly to parameters outside the adaptive denominator.
- **Q5:** Classical U-curve: increasing capacity lowers bias and raises variance until an optimal sweet spot. Double Descent: as capacity reaches the *interpolation threshold* ($N_{\text{params}} \approx N_{\text{samples}}$), test error spikes because the model contorts to fit noisy labels exactly; beyond the threshold (over-parameterized regime), minimum-norm / implicit regularization finds smoother interpolating solutions and test error drops again.
- **Q6:** (a) L1 penalty $\lambda |w|$ adds constant push $\pm \lambda$ toward $0$, driving small weights to exact $0$; L2 penalty $\frac{\lambda}{2}w^2$ adds proportional pull $\lambda w$, shrinking large weights faster without zeroing them out. (b) Inverted dropout scales active units by $\frac{1}{1-p}$ during training so no scaling is needed at inference (`eval()`). BatchNorm uses mini-batch $(\mu_B, \sigma_B^2)$ in `train()` and accumulated exponential running stats $(\hat{\mu}, \hat{\sigma}^2)$ in `eval()`.
- **Q7:** Parameter sharing applies the same $K\times K$ kernel across all spatial positions (drastically fewer weights than dense MLP). Locality limits each neuron to a local neighborhood. Conv is *equivariant* to translation ($f(\text{shift}(x)) = \text{shift}(f(x))$); pooling gives local *invariance* to small shifts.
- **Q8:** Two $3\times 3$ layers achieve a $5\times 5$ receptive field with $2(9C^2) = 18C^2 < 25C^2$ parameters and 2 non-linearities instead of 1. $1\times 1$ convs reduce channel depth $C_{\text{in}} \to C_{\text{mid}}$ before spatial $3\times 3$ / $5\times 5$ kernels, cutting MACs sharply.
- **Q9:** Vanishing concerns gradient *norm* shrinking; *shattered gradients* occur when deep plain ReLU networks lose spatial correlation in gradients (behaving like white noise). With $y = F(x) + x$, $\frac{\partial \mathcal{L}}{\partial x} = \frac{\partial \mathcal{L}}{\partial y}(I + \frac{\partial F}{\partial x})$, keeping an uncorrupted identity gradient path.
- **Q10:** Depthwise applies 1 $K\times K$ filter per input channel ($K^2 C_{\text{in}}$); Pointwise mixes across channels via $1\times 1$ ($C_{\text{in}} C_{\text{out}}$). Ratio $= \frac{1}{C_{\text{out}}} + \frac{1}{K^2} \approx \frac{1}{9}$ for $3\times 3$ and large $C_{\text{out}}$.
- **Q11:** Small + Similar → Freeze backbone, train new head; Small + Distant → Freeze early blocks, fine-tune later blocks carefully + strong augmentation; Large + Similar → Fine-tune full network with low LR; Large + Distant → Fine-tune full network or train from scratch.
- **Q12:** Same $W_{hh}, W_{xh}$ reused at every $t=1\dots T$. $\frac{\partial h_T}{\partial h_1} = \prod_{t=2}^T \text{diag}(1-h_t^2)W_{hh}^\top$; spectral radius $<1$ causes vanishing, $>1$ causes exploding (mitigated by gradient clipping & gating).
- **Q13:** LSTM: $f_t = \sigma(W_f[h_{t-1},x_t]+b_f)$, $i_t = \sigma(W_i[h_{t-1},x_t]+b_i)$, $\tilde{c}_t = \tanh(W_c[h_{t-1},x_t]+b_c)$, $c_t = f_t\odot c_{t-1} + i_t\odot \tilde{c}_t$, $o_t = \sigma(W_o[h_{t-1},x_t]+b_o)$, $h_t = o_t\odot\tanh(c_t)$. When $f_t \approx 1$, $\frac{\partial c_t}{\partial c_{t-1}} \approx f_t \approx 1$, avoiding repeated non-linear Jacobian squashing. GRU merges $c_t$ and $h_t$ using update gate $z_t$ and reset gate $r_t$ ($3$ gates instead of $4$).
- **Q14:** BoW/TF-IDF: high-dimensional sparse, ignore order, no semantics. Word2Vec/GloVe: dense low-dim static embeddings capturing semantic similarity, fail on polysemy (one vector per word type) & OOV. Transformers: subword tokenization (no OOV) + context-dependent representations per occurrence.
- **Q15:** Fixed-length final encoder state loses early-token details as sequence length grows. Attention lets decoder compute weighted sum $c_i = \sum_j \alpha_{ij} h_j$ over all encoder states $h_j$. Bahdanau: $e_{ij} = v_a^\top \tanh(W_a s_{i-1} + U_a h_j)$; Luong: $e_{ij} = s_i^\top W_a h_j$ (or $s_i^\top h_j$).
- **Q16:** If $q_m, k_m$ are i.i.d. with mean $0$ and variance $1$, $\text{Var}(q^\top k) = \sum_{m=1}^{d_k} \text{Var}(q_m k_m) = d_k$. Dividing by $\sqrt{d_k}$ restores $\text{Var} = 1$, preventing large logits from pushing Softmax into near-zero gradient saturation.
- **Q17:** MHA allows different heads to attend simultaneously to syntactic, positional, and semantic relationships in parallel subspaces of size $d_k = d_{\text{model}}/h$. Without positional encodings, self-attention is permutation-equivariant and cannot tell "dog bites man" from "man bites dog".
- **Q18:** Sequences vary in length and batch sizes can be small; LayerNorm normalizes across the $d_{\text{model}}$ features of each token independently. Pre-LN (`x + Sublayer(LN(x))`) keeps an identity residual highway from input to output, avoiding gradient spikes and warmup fragility seen in Post-LN (`LN(x + Sublayer(x))`).
- **Q19:** Encoder-only (BERT): bidirectional mask, MLM pretraining, classification/NER/QA. Decoder-only (GPT): causal mask, next-token prediction, autoregressive generation. Encoder–Decoder (T5/BART): bidirectional encoder + causal decoder + cross-attention, seq2seq translation/summarization.
- **Q20:** Split $H\times W\times C$ into $N = HW/P^2$ patches of size $P^2 C$, linearly project to $D$, prepend `[CLS]`, add $(N+1)\times D$ positional embeddings, pass through $L$ Transformer encoder blocks, classify from `[CLS]` state. CNNs have strong locality & equivariance inductive bias (better on small data); ViT has global receptive field from layer 1 and scales better with massive data/pretraining.
- **Q21:** Undercomplete forces compression via $d_z < d_x$. Overcomplete needs regularization to prevent copying: Sparse AE penalizes hidden activations (L1 / KL); Denoising AE corrupts input $\tilde{x}$ and predicts clean $x$, forcing the model to learn the underlying data manifold. Anomalies fail to lie on the learned manifold and yield high reconstruction error.
- **Q22:** Deterministic AEs map training points to disconnected latent regions, so random $z$ samples land in "holes" and decode to garbage. VAE models $q_\phi(z|x) = \mathcal{N}(\mu, \text{diag}(\sigma^2))$ regularized toward $\mathcal{N}(0,I)$ via $D_{\text{KL}}$. Sampling directly breaks backprop; reparameterizing $z = \mu + \sigma \odot \varepsilon$ ($\varepsilon \sim \mathcal{N}(0,I)$) makes gradients flow smoothly through $\mu$ and $\sigma$.
- **Q23:** Full fine-tuning requires storing model weights + gradients + 2 AdamW state tensors per parameter ($\approx 16$ bytes/param in FP32 or mixed precision). LoRA freezes $W_0$ and optimizes tiny rank-$r$ factors $A, B$ ($\Delta W = \frac{\alpha}{r}BA$). After training, $W_0 + \frac{\alpha}{r}BA$ can be merged into one matrix with $0$ extra latency.
- **Q24:** Temperature $T > 1$ softens teacher logits so non-target classes reveal relational structure ("dark knowledge") for the student. Affine INT8 quantization maps real $x$ to integer $q = \text{clamp}(\text{round}(x/S) + Z, 0, 255)$ with $S = \frac{x_{\max}-x_{\min}}{255}$, cutting memory $4\times$ and enabling faster integer arithmetic on edge hardware.

---

### Key for Numerical Problems (N1–N18)

**N1.**
1. $z_1 = 0.5(2.0) + 0.2 = 1.2$; $a_1 = \text{ReLU}(1.2) = 1.2$; $\hat{y} = 1.5(1.2) - 0.1 = 1.7$; $\mathcal{L} = \frac{1}{2}(1.7 - 3.0)^2 = \frac{1}{2}(-1.3)^2 = \mathbf{0.845}$.
2. $\frac{\partial \mathcal{L}}{\partial \hat{y}} = \hat{y} - y = -1.3$.
   - $\frac{\partial \mathcal{L}}{\partial w_2} = (-1.3)(a_1) = (-1.3)(1.2) = \mathbf{-1.56}$
   - $\frac{\partial \mathcal{L}}{\partial b_2} = \mathbf{-1.3}$
   - $\frac{\partial \mathcal{L}}{\partial a_1} = (-1.3)(w_2) = (-1.3)(1.5) = -1.95$; since $z_1 > 0$, $\frac{\partial a_1}{\partial z_1} = 1$.
   - $\frac{\partial \mathcal{L}}{\partial w_1} = (-1.95)(x) = (-1.95)(2.0) = \mathbf{-3.90}$
   - $\frac{\partial \mathcal{L}}{\partial b_1} = \mathbf{-1.95}$
3. $w_2^{\text{new}} = 1.5 - 0.1(-1.56) = \mathbf{1.656}$; $w_1^{\text{new}} = 0.5 - 0.1(-3.90) = \mathbf{0.890}$.

**N2.**
1. $\hat{p} = \frac{1}{1 + e^{-1.2}} \approx \frac{1}{1 + 0.301194} \approx \mathbf{0.7685}$.
2. Since $y = 0$, $\mathcal{L} = -\ln(1 - 0.768525) = -\ln(0.231475) \approx \mathbf{1.4633}$ (exact: $\ln(1 + e^{1.2}) \approx 1.4633$).
3. $\frac{\partial \mathcal{L}}{\partial z} = \hat{p} - y = 0.7685 - 0 = \mathbf{0.7685}$.

**N3.**
1. $e^2 \approx 7.3891$, $e^1 \approx 2.7183$, $e^0 = 1.0$; sum $= 11.1073$. $p \approx \mathbf{[0.6652,\; 0.2447,\; 0.0900]}$.
2. $\mathcal{L} = -\ln(0.244728) \approx \mathbf{1.4076}$.
3. $\frac{\partial \mathcal{L}}{\partial z} = p - [0, 1, 0] \approx \mathbf{[0.6652,\; -0.7553,\; 0.0900]}$.

**N4.**
1. Momentum: $v_1 = 0.9(0) + 4.0 = 4.0$; $\theta_1 = 2.0 - 0.1(4.0) = \mathbf{1.6000}$.
2. Adam ($t=1$):
   - $m_1 = 0.9(0) + 0.1(4.0) = 0.4$; $s_1 = 0.999(0) + 0.001(16.0) = 0.016$.
   - $\hat{m}_1 = \frac{0.4}{1 - 0.9^1} = 4.0$; $\hat{s}_1 = \frac{0.016}{1 - 0.999^1} = 16.0$.
   - $\theta_1 = 2.0 - 0.1 \cdot \frac{4.0}{\sqrt{16.0} + 10^{-8}} \approx 2.0 - 0.1(1.0) = \mathbf{1.9000}$.

**N5.**
1. (a) He: $\text{Var}(W) = \frac{2}{512} = \frac{1}{256} \approx \mathbf{0.003906}$, $\sigma = \frac{1}{16} = \mathbf{0.0625}$.
   (b) Xavier: $\text{Var}(W) = \frac{2}{512+256} = \frac{2}{768} \approx \mathbf{0.002604}$, $\sigma \approx \mathbf{0.0510}$.
2. He Uniform: $\frac{a^2}{3} = \frac{2}{512} \implies a = \sqrt{\frac{6}{512}} \approx \mathbf{0.1083}$.

**N6.**
1. Shapes:
   - Input: $(1, 3, 64, 64)$
   - After L1 (`k=5, s=1, p=2`): $\lfloor (64+4-5)/1 \rfloor + 1 = 64 \implies \mathbf{(1, 16, 64, 64)}$
   - After L2 (`MaxPool 2x2, s=2`): $\mathbf{(1, 16, 32, 32)}$
   - After L3 (`k=3, s=2, p=1`): $\lfloor (32+2-3)/2 \rfloor + 1 = 16 \implies \mathbf{(1, 32, 16, 16)}$ (BN preserves shape)
   - After Flatten: $32 \times 16 \times 16 = \mathbf{8192}$; after Linear: $\mathbf{(1, 10)}$.
2. Parameters:
   - L1: $(3 \times 5 \times 5 + 1) \times 16 = 76 \times 16 = \mathbf{1{,}216}$
   - L2 (MaxPool): $\mathbf{0}$
   - L3 Conv (no bias): $16 \times 32 \times 3 \times 3 = \mathbf{4{,}608}$; BN32 ($\gamma, \beta$): $2 \times 32 = \mathbf{64}$ (L3 total $= \mathbf{4{,}672}$)
   - L4 Linear: $(8192 + 1) \times 10 = \mathbf{81{,}930}$
   - **Grand Total:** $1{,}216 + 0 + 4{,}672 + 81{,}930 = \mathbf{87{,}818}$.

**N7.**
- Start: $r_0 = 1, j_0 = 1$.
- L1 ($k=3, s=1$): $r_1 = 1 + (3-1)(1) = \mathbf{3}$, $j_1 = 1 \cdot 1 = \mathbf{1}$.
- L2 ($k=2, s=2$): $r_2 = 3 + (2-1)(1) = \mathbf{4}$, $j_2 = 1 \cdot 2 = \mathbf{2}$.
- L3 ($k=3, s=1$): $r_3 = 4 + (3-1)(2) = \mathbf{8}$, $j_3 = 2 \cdot 1 = \mathbf{2}$.
- L4 ($k=3, s=2$): $r_4 = 8 + (3-1)(2) = \mathbf{12}$, $j_4 = 2 \cdot 2 = \mathbf{4}$.

**N8.**
1. Parameters:
   - Standard: $64 \times 128 \times 3 \times 3 = \mathbf{73{,}728}$.
   - Depthwise Separable: $(64 \times 3 \times 3) + (64 \times 128 \times 1 \times 1) = 576 + 8{,}192 = \mathbf{8{,}768}$.
2. MACs on $28\times 28 = 784$ output positions:
   - Standard: $784 \times 73{,}728 = \mathbf{57{,}802{,}752}$.
   - Depthwise Separable: $784 \times 8{,}768 = \mathbf{6{,}874{,}112}$.
   - Reduction: $\frac{73728 - 8768}{73728} = \frac{64960}{73728} \approx \mathbf{88.11\%}$ reduction (~$8.41\times$ smaller!).

**N9.**
1. ResNet Bottleneck (`256 → 64 → 64 → 256`, no bias + BN):
   - Conv1 ($1\times 1$): $256 \times 64 = 16{,}384$; BN1: $128$
   - Conv2 ($3\times 3$): $64 \times 64 \times 9 = 36{,}864$; BN2: $128$
   - Conv3 ($1\times 1$): $64 \times 256 = 16{,}384$; BN3: $512$
   - **Total:** $16{,}384 + 36{,}864 + 16{,}384 + (128+128+512) = 69{,}632 + 768 = \mathbf{70{,}400}$.
2. Inception $5\times 5$ MACs/pixel:
   - Direct $5\times 5$ (`192 → 32`): $192 \times 32 \times 25 = \mathbf{153{,}600}$.
   - With $1\times 1$ bottleneck (`192 → 16 → 32`): $(192 \times 16 \times 1) + (16 \times 32 \times 25) = 3{,}072 + 12{,}800 = \mathbf{15{,}872}$ (~$9.68\times$ fewer MACs!).

**N10.** ($D=64, H=128$)
- 1 bias per gate ($H$): $H(D+H+1) = 128(64+128+1) = 128 \times 193 = 24{,}704$ per gate.
  1. Vanilla RNN ($1$ gate): $\mathbf{24{,}704}$ (PyTorch `nn.RNN` with `b_ih+b_hh`: $24{,}832$).
  2. GRU ($3$ gates): $3 \times 24{,}704 = \mathbf{74{,}112}$ (PyTorch `nn.GRU`: $3 \times 24{,}832 = 74{,}496$).
  3. LSTM ($4$ gates): $4 \times 24{,}704 = \mathbf{98{,}816}$ (PyTorch `nn.LSTM`: $4 \times 24{,}832 = 99{,}328$).
  4. Bi-LSTM ($2$ directions): $\mathbf{197{,}632}$ (PyTorch `bidirectional=True`: $198{,}656$).

**N11.**
1. $QK^\top = \begin{bmatrix} 1\cdot 1 + 0 + 0 + 0 & 0 + 0 + 1\cdot 1 + 0 \\ 0 + 2\cdot 1 + 0 + 0 & 0 + 2\cdot 1 + 0 + 0 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 2 & 2 \end{bmatrix}$.
2. Scaled scores $S = \frac{1}{2} QK^\top = \begin{bmatrix} 0.5 & 0.5 \\ 1.0 & 1.0 \end{bmatrix}$. Row-wise Softmax gives uniform weights since entries in each row are equal:
   $$A = \begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix}.$$
3. $Z = A V = \begin{bmatrix} 0.5 & 0.5 \\ 0.5 & 0.5 \end{bmatrix}\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix} = \mathbf{\begin{bmatrix} 0.5 & 1.0 \\ 0.5 & 1.0 \end{bmatrix}}$.

**N12.**
With causal mask ($S_{1,2} = -\infty$):
$$S_{\text{causal}} = \begin{bmatrix} 0.5 & -\infty \\ 1.0 & 1.0 \end{bmatrix} \implies A_{\text{causal}} = \begin{bmatrix} 1.0 & 0.0 \\ 0.5 & 0.5 \end{bmatrix}.$$
$$Z_{\text{causal}} = A_{\text{causal}} V = \mathbf{\begin{bmatrix} 1.0 & 0.0 \\ 0.5 & 1.0 \end{bmatrix}}.$$
*(Token 1 can only attend to itself $[1,0]$; token 2 attends equally to tokens 1 and 2.)*

**N13.**
1. $d_k = d_v = 512 / 8 = \mathbf{64}$.
2. MHA ($4$ linear projections of $512 \to 512$ with bias): $4 \times (512 \times 512 + 512) = 4 \times 262{,}656 = \mathbf{1{,}050{,}624}$.
   FFN (`512 → 2048 → 512` with bias): $(512 \times 2048 + 2048) + (2048 \times 512 + 512) = 1{,}050{,}624 + 1{,}049{,}088 = \mathbf{2{,}099{,}712}$.
3. Attention score tensor shape $(B, h, N, N) = (4, 8, 1024, 1024) \implies 4 \times 8 \times 1{,}048{,}576 = \mathbf{33{,}554{,}432}$ floats (~134.2 MB in FP32).

**N14.**
1. $N = (224/16)\times(224/16) = 14 \times 14 = \mathbf{196}$ patches; total sequence length $L = 196 + 1 = \mathbf{197}$.
2. Raw patch dim $= 16 \times 16 \times 3 = \mathbf{768}$. Patch projection (`Linear(768, 768)`): $768 \times 768 + 768 = \mathbf{590{,}592}$ params. Positional embedding shape: $\mathbf{(1, 197, 768)} \implies 197 \times 768 = \mathbf{151{,}296}$ params.

**N15.**
1. Compression ratio $= \frac{784}{32} = \mathbf{24.5:1}$.
2. Encoder: $(784\times 256 + 256) + (256\times 32 + 32) = 200{,}960 + 8{,}224 = \mathbf{209{,}184}$.
   Decoder: $(32\times 256 + 256) + (256\times 784 + 784) = 8{,}448 + 201{,}488 = \mathbf{209{,}936}$.
   Total $= \mathbf{419{,}120}$.

**N16.**
1. $\sigma_1 = \exp(0) = \mathbf{1.0}$; $\sigma_2 = \exp(\frac{1}{2}\ln 0.25) = \sqrt{0.25} = \mathbf{0.5}$. So $\sigma = [1.0, 0.5]$.
2. $z = \mu + \sigma \odot \varepsilon = [1.0 + 1.0(0.4),\; -0.5 + 0.5(-0.8)] = \mathbf{[1.4,\; -0.9]}$.
3. $D_{\text{KL}}$:
   - Dim 1: $-\frac{1}{2}(1 + 0 - 1.0^2 - 1.0^2) = -\frac{1}{2}(-1) = 0.5$
   - Dim 2: $-\frac{1}{2}(1 + \ln(0.25) - (-0.5)^2 - 0.25) = -\frac{1}{2}(1 - 1.3863 - 0.25 - 0.25) = -\frac{1}{2}(-0.8863) = 0.44315$
   - Total $D_{\text{KL}} \approx \mathbf{0.9431}$.

**N17.**
1. Per layer (6 matrices): $4(4096^2) + 2(4096 \times 11008) = 67{,}108{,}864 + 90{,}177{,}536 = \mathbf{157{,}286{,}400}$ params ($\approx 5.033\text{B}$ across $32$ layers).
2. LoRA on $W_Q, W_V$ ($r=16$, 2 matrices/layer): per matrix $= 16(4096+4096) = 131{,}072$; per layer $= 262{,}144$; across $32$ layers $= \mathbf{8{,}388{,}608}$ (~8.39M).
   Percentage trained: $\frac{8{,}388{,}608}{5{,}033{,}164{,}800} \times 100\% \approx \mathbf{0.1667\%}$.

**N18.**
1. Weight memory:
   - FP32 ($4$ B/param): $7 \times 4 = \mathbf{28\text{ GB}}$ ($\approx 26.08\text{ GiB}$)
   - FP16 ($2$ B/param): $7 \times 2 = \mathbf{14\text{ GB}}$ ($\approx 13.04\text{ GiB}$)
   - INT8 ($1$ B/param): $7 \times 1 = \mathbf{7\text{ GB}}$ ($\approx 6.52\text{ GiB}$).
2. Asymmetric UINT8 ($[0, 255]$) for $[-0.6, 1.4]$:
   - $S = \frac{1.4 - (-0.6)}{255 - 0} = \frac{2.0}{255} \approx \mathbf{0.007843}$.
   - $Z = \text{round}\!\left(0 - \frac{-0.6}{0.007843}\right) = \text{round}(76.5) = \mathbf{77}$ (or $76$ depending on tie-break; using $Z=77$: $q = \text{round}(0.2 / 0.007843) + 77 = 26 + 77 = \mathbf{103}$; reconstructed $\hat{x} = S(q - Z) = 0.007843 \times 26 \approx 0.2039$).
