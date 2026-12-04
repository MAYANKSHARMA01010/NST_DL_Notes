# Deep Learning End-Semester Practice Objective Bank

**Course:** Deep Learning (`CSA01C3302`) · **Written Exam Section A Format (20 Marks)**
*Includes: Multiple-Choice Questions · Match the Following · Fill in the Blanks · True / False*
*(Weighted heavily toward Post-MidSem Units 4–8 & AI Engineering Deployment, plus Pre-MidSem Units 1–3.)*

---

## Part A: Multiple-Choice Questions (25 Questions)

**1.** In a 2D convolution layer without bias, an input tensor of shape $(1, 64, 32, 32)$ is passed through `nn.Conv2d(64, 128, kernel_size=3, stride=2, padding=1)`. What is the output spatial shape $(H_{\text{out}}, W_{\text{out}})$?
- A. $(15, 15)$
- B. $(16, 16)$
- C. $(17, 17)$
- D. $(32, 32)$

**2.** Why do standard deep networks without skip connections suffer from the *shattered gradients* problem?
- A. Learning rates become too large near the output layer
- B. Gradients look increasingly like uncorrelated white noise with depth, destroying spatial correlation between nearby inputs
- C. ReLU sets all negative pre-activations to 1
- D. BatchNorm divides by zero at every epoch

**3.** Which architectural innovation in MobileNet / Xception factorizes a standard $K \times K \times C_{\text{in}} \times C_{\text{out}}$ convolution into two cheaper stages?
- A. Dilated $1 \times 1$ convolution
- B. Depthwise separable convolution (depthwise spatial $K \times K$ followed by pointwise $1 \times 1$)
- C. Global average pooling before every conv block
- D. Transposed convolution

**4.** In ResNet, a basic residual block computes $y = F(x) + x$. If the spatial size is halved ($s=2$) and channel count doubles from $64$ to $128$, what must happen to the skip branch?
- A. Drop the skip connection completely
- B. Use a $1 \times 1$ convolution with `stride=2` (and usually BatchNorm) to match channels and spatial dimensions
- C. Pad $x$ with random noise
- D. Apply Softmax along the channel dimension

**5.** Which of the following best describes *why* Inception modules use $1 \times 1$ convolutions before $3 \times 3$ and $5 \times 5$ branches?
- A. To increase spatial height and width
- B. To act as bottleneck channel-reduction layers that sharply lower FLOPs and parameters
- C. To eliminate all non-linearities from the network
- D. To replace Softmax at the classifier head

**6.** When performing **feature-extraction transfer learning** on a small target dataset (e.g., 500 medical images) using an ImageNet-pretrained ResNet-50, what is the standard practice?
- A. Freeze the convolutional backbone (`requires_grad = False`), replace the final `fc` layer, and train only the new head
- B. Re-initialize all weights from scratch with zero initialization
- C. Freeze only the final linear layer and train the early edge detectors with a large learning rate
- D. Remove all BatchNorm layers

**7.** In a vanilla RNN, why does the gradient $\frac{\partial \mathcal{L}_T}{\partial h_1}$ frequently vanish or explode for long sequences?
- A. Repeated multiplication by the recurrent weight Jacobian $\prod_{t=2}^T \frac{\partial h_t}{\partial h_{t-1}}$ scales exponentially with sequence length $T$
- B. RNNs cannot accept variable-length inputs
- C. Softmax outputs sum to zero
- D. Hidden states are always initialized to infinity

**8.** Which LSTM mechanism creates a nearly uninterrupted "gradient highway" across time steps, mitigating vanishing gradients?
- A. The sigmoid output activation on the vocabulary head
- B. The additive cell-state update $c_t = f_t \odot c_{t-1} + i_t \odot \tilde{c}_t$
- C. Dropout applied only to input embeddings
- D. ReLU applied inside the forget gate

**9.** Compared to an LSTM with the same hidden dimension $H$ and input dimension $D$, a GRU has:
- A. More parameters (4 gate matrices vs 3) and two state vectors $(h_t, c_t)$
- B. Fewer parameters (3 gate matrices: update, reset, candidate vs 4 in LSTM) and merges cell & hidden state into a single vector $h_t$
- C. No non-linearities
- D. An external attention matrix built in

**10.** In a sequence-to-sequence Encoder–Decoder model *without* attention, what is the primary bottleneck?
- A. The decoder cannot access any future target tokens during inference
- B. The entire variable-length source sequence must be compressed into a single fixed-size context vector $c$, causing information loss on long sequences
- C. Teacher forcing prevents training
- D. Cross-entropy cannot be computed on text

**11.** How do **Bahdanau** (additive) and **Luong** (multiplicative) attention differ in computing alignment scores $e_{ij}$?
- A. Bahdanau passes $[s_{i-1}; h_j]$ through a learned feed-forward layer with $\tanh$: $v_a^\top \tanh(W_a s_{i-1} + U_a h_j)$, while Luong uses bilinear/dot-product scoring $s_i^\top W_a h_j$ or $s_i^\top h_j$
- B. Bahdanau is only used for images while Luong is only for audio
- C. Luong requires $10\times$ more parameters than Bahdanau
- D. Bahdanau does not use Softmax to normalize attention weights

**12.** In Scaled Dot-Product Self-Attention, $\text{Attention}(Q,K,V) = \text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$, why do we divide by $\sqrt{d_k}$?
- A. To force attention weights to become negative
- B. Because dot products grow in variance proportional to $d_k$; dividing by $\sqrt{d_k}$ keeps unit variance so Softmax does not saturate into tiny-gradient regions
- C. To make the sequence length equal to $d_k$
- D. To convert causal attention into cross-attention

**13.** Why does a Transformer Encoder require **Positional Encodings** (sinusoidal or learned) added to token embeddings?
- A. Self-attention is permutation-equivariant and has no built-in notion of token order
- B. Positional encodings replace LayerNorm
- C. Without positional encodings, matrix multiplication $QK^\top$ is undefined
- D. To reduce vocabulary size

**14.** In a **Decoder-only** Transformer (e.g., GPT), what is the purpose of the upper-triangular $-\infty$ causal mask applied before Softmax?
- A. To mask out padding tokens only
- B. To prevent position $i$ from attending to future positions $j > i$, preserving autoregressive causality during parallel training
- C. To normalize gradients across batch items
- D. To compute Masked Language Modeling (MLM) loss

**15.** Which statement accurately distinguishes **BERT** (Encoder-only) from **GPT** (Decoder-only)?
- A. BERT uses bidirectional self-attention and Masked Language Modeling (MLM); GPT uses causal masked self-attention and Next-Token Prediction (autoregressive LM)
- B. BERT uses cross-attention over image patches while GPT uses RNNs
- C. GPT uses bidirectional attention while BERT uses causal masking
- D. Both require an encoder–decoder cross-attention block

**16.** In a **Vision Transformer (ViT)**, a $224 \times 224 \times 3$ image is split into $16 \times 16$ patches with embedding dimension $D=768$. Excluding the `[CLS]` token, how many patch tokens enter the Transformer encoder, and what is the flattened dimension of each raw patch?
- A. $14$ tokens, $256$-dim
- B. $196$ tokens, $768$-dim ($16 \times 16 \times 3$)
- C. $256$ tokens, $196$-dim
- D. $768$ tokens, $196$-dim

**17.** Why do Vision Transformers typically require larger datasets (or strong pretraining/augmentation) than CNNs to generalize well from scratch?
- A. ViTs have no activation functions
- B. ViTs lack CNN inductive biases (locality and translation equivariance) and must learn spatial structure from data via global self-attention
- C. ViTs cannot process RGB images
- D. ViTs have fewer parameters than LeNet-5

**18.** Why is an **overcomplete** autoencoder (latent dimension $d_z \ge d_x$) without any regularization dangerous?
- A. It cannot converge under Adam
- B. It can trivially learn the identity function $g(f(x)) = x$, copying inputs without discovering meaningful latent structure
- C. Its KL divergence becomes negative
- D. It always outputs zeros

**19.** In a **Variational Autoencoder (VAE)**, what is the role of the **Reparameterization Trick** ($z = \mu + \sigma \odot \varepsilon,\;\varepsilon \sim \mathcal{N}(0, I)$)?
- A. To eliminate the decoder completely
- B. To move stochastic sampling to an external parameter-free noise variable $\varepsilon$ so gradients can backpropagate through $\mu$ and $\sigma$
- C. To convert MSE into Hinge Loss
- D. To quantize latent codes to 8-bit integers

**20.** The VAE training objective maximizes the ELBO, which corresponds to minimizing:
- A. $\text{Reconstruction Loss} - \text{L1 Weight Penalty}$
- B. $\text{Reconstruction Loss} + D_{\text{KL}}\!\left(q_\phi(z|x)\,\|\,p(z)\right)$
- C. $\text{Cross-Entropy} \times \text{Perplexity}$
- D. $\text{Gini Impurity} + \text{Entropy}$

**21.** Which problem is **LoRA (Low-Rank Adaptation)** designed to solve when fine-tuning large pretrained Transformers?
- A. Removing positional embeddings at inference time
- B. Freezing the pretrained weight matrix $W_0 \in \mathbb{R}^{d \times k}$ and injecting a low-rank trainable update $\Delta W = B A$ ($r \ll \min(d, k)$), drastically reducing trainable parameters and optimizer memory
- C. Converting RNNs into CNNs
- D. Replacing Softmax with ReLU

**22.** In **Knowledge Distillation**, a compact *student* model is trained to mimic a large *teacher* model. What provides richer training signal ("dark knowledge") than hard one-hot ground-truth labels alone?
- A. The teacher's soft probability distribution (logits scaled by temperature $T > 1$)
- B. Random Gaussian noise added to the test set
- C. Zeroing out the teacher's weights
- D. Using BatchNorm with `momentum=0`

**23.** Moving a model's weights from **FP32** (32-bit float) to **INT8** (8-bit integer) post-training quantization reduces model weight memory footprint by approximately:
- A. $2\times$
- B. $4\times$
- C. $8\times$
- D. $16\times$

**24.** During inference (`model.eval()`), how do **BatchNorm** and **Dropout** behave compared to training (`model.train()`)?
- A. BatchNorm uses running mean/variance instead of batch statistics, and Dropout is disabled (passes scaled/identity activations without dropping)
- B. Both behave identically in train and eval mode
- C. Dropout drops *more* units in eval mode; BatchNorm freezes weights
- D. BatchNorm is disabled in eval mode

**25.** Why is **He (Kaiming) initialization** ($\text{Var}(W) = \frac{2}{n_{\text{in}}}$) preferred over Xavier initialization ($\text{Var}(W) = \frac{1}{n_{\text{in}}}$ or $\frac{2}{n_{\text{in}}+n_{\text{out}}}$) for deep ReLU networks?
- A. ReLU zeroes out roughly half of the negative pre-activations, halving signal variance per layer; the factor of $2$ compensates to preserve activation/gradient variance across depth
- B. Xavier initialization produces NaNs on integers
- C. He initialization sets all weights equal to $1$
- D. He initialization eliminates the need for backpropagation

---

## Part B: Match the Following (10 Sets — Exam Style: 5 Pairs per Set)

### Set 1: Optimization & Regularization
Match Column A with Column B:
- 1. `SGD with Momentum` — (a) Combines adaptive per-parameter LR with decoupled weight decay
- 2. `AdamW` — (b) Accumulates squared gradients monotonically, causing LR to shrink toward zero
- 3. `AdaGrad` — (c) Maintains EWMA of past gradients to damp oscillations in ravines
- 4. `L1 Regularization` — (d) Stops training when validation loss stops improving
- 5. `Early Stopping` — (e) Induces exact sparsity in weights via constant-magnitude subgradient

### Set 2: CNN & Vision Architectures
Match Column A with Column B:
- 1. `LeNet-5` — (a) $1 \times 1$ bottleneck + multi-scale parallel conv branches ($1\times1, 3\times3, 5\times5$, pool)
- 2. `VGG-16` — (b) Identity skip connections ($F(x)+x$) solving degradation in very deep networks
- 3. `GoogLeNet (Inception v1)` — (c) Early CNN for digit recognition (tanh/avg-pool, $32\times32$ input)
- 4. `ResNet` — (d) Uniform stacks of $3\times3$ convolutions showing two $3\times3$ match a $5\times5$ receptive field
- 5. `Vision Transformer (ViT)` — (e) Splits images into $P\times P$ patches + `[CLS]` token + global self-attention

### Set 3: Sequence Models, Attention & Transformers
Match Column A with Column B:
- 1. `LSTM Forget Gate` — (a) Projects queries from decoder and keys/values from encoder
- 2. `Cross-Attention` — (b) Normalizes across features within each individual token independently of batch size
- 3. `Layer Normalization` — (c) Uses sigmoid $\sigma(\cdot)$ to decide what fraction of previous cell state $c_{t-1}$ to retain
- 4. `Masked Self-Attention` — (d) Applies $-\infty$ upper-triangular mask before Softmax in autoregressive decoders
- 5. `TF-IDF` — (e) Sparse statistical text representation weighting term frequency by inverse document frequency

### Set 4: Autoencoders, VAEs & LLM Deployment
Match Column A with Column B:
- 1. `Undercomplete Autoencoder` — (a) Adds noise to input $\tilde{x}$ and trains to reconstruct clean $x$
- 2. `Denoising Autoencoder` — (b) Penalizes latent divergence $D_{\text{KL}}(q_\phi(z|x)\,\|\,\mathcal{N}(0,I))$ for smooth generation
- 3. `Variational Autoencoder (VAE)` — (c) Enforces bottleneck dimension $d_z < d_x$ to force compression
- 4. `LoRA` — (d) Freezes $W_0$ and learns low-rank matrices $A \in \mathbb{R}^{r\times k}, B \in \mathbb{R}^{d\times r}$
- 5. `INT8 Quantization` — (e) Maps FP32 weights/activations to 8-bit integers via scale & zero-point

---

## Part C: Fill in the Blanks (15 Questions)

**1.** A single perceptron computes a linear boundary $w^\top x + b = 0$ and therefore **cannot** solve the non-linearly separable ________ logic gate without at least one hidden layer.

**2.** Under Gaussian noise assumptions, maximizing the conditional log-likelihood (MLE) of a regression model reduces to minimizing the ________ loss function.

**3.** The output spatial dimension formula for a 2D convolution (or pooling) with input size $H_{\text{in}}$, kernel size $K$, padding $P$, and stride $S$ is $\lfloor \frac{H_{\text{in}} + 2P - K}{S} \rfloor +$ ________.

**4.** In a $C$-class classification task, the standard output activation paired with Categorical Cross-Entropy loss (or built into `nn.CrossEntropyLoss` via log-sum-exp) is ________.

**5.** In Nesterov Accelerated Gradient (NAG), the gradient is evaluated at the ________ position $\theta_t - \gamma v_{t-1}$ rather than the current position $\theta_t$.

**6.** Unlike Batch Normalization (which normalizes across the batch dimension for each channel/feature), ________ normalizes across the feature dimension for each single sample/token, making it ideal for variable-length sequence models and Transformers.

**7.** In a standard 1-layer unidirectional LSTM with input size $D$ and hidden size $H$, there are $4$ gates, giving a total of $4 \times (H \cdot (D + H) + H)$ parameters (assuming one bias vector per gate). For $D=10, H=20$ (with single bias per gate), the parameter count is ________.

**8.** In Scaled Dot-Product Attention, if $Q, K, V \in \mathbb{R}^{N \times d_k}$, the attention score matrix $QK^\top$ has shape ________.

**9.** In Multi-Head Attention with model dimension $d_{\text{model}} = 512$ and $h = 8$ heads, each head has key/query/value dimension $d_k = d_v =$ ________.

**10.** BERT is pretrained primarily using ________ Language Modeling (MLM) and Next Sentence Prediction, whereas GPT is pretrained using causal ________-token prediction.

**11.** In ViT, prepending a learnable ________ token to the sequence of $N$ patch embeddings yields a sequence of length $N + 1$ whose final encoder output vector is fed to the classification head.

**12.** In a Sparse Autoencoder, sparsity in the hidden/latent activations is enforced either by adding an ________ penalty on activations or a KL divergence sparsity constraint.

**13.** In a VAE, the closed-form KL divergence between $q(z|x) = \mathcal{N}(\mu, \sigma^2)$ and prior $p(z) = \mathcal{N}(0, 1)$ for a 1D latent variable is $-\frac{1}{2}\left(1 + \log(\sigma^2) - \mu^2 - \underline{\hspace{2cm}}\right)$.

**14.** In LoRA, if a frozen weight matrix $W_0$ has shape $1024 \times 1024$ and rank $r = 8$, the trainable matrices $A$ and $B$ together contain only ________ parameters (compared to $1,048,576$ in $W_0$).

**15.** Receptive field recurrence for layer $l$ with kernel size $k_l$ and cumulative stride $j_{l-1} = \prod_{i=1}^{l-1} s_i$ is $r_l = r_{l-1} + (k_l - 1) \times$ ________.

---

## Part D: True / False Statements (15 Questions)

*(In the exam, briefly justify false statements in one line for mental verification.)*

**1.** **True / False:** Zero-initializing all weights in a multi-layer perceptron prevents neurons in the same layer from breaking symmetry, causing them to learn identical features forever.

**2.** **True / False:** Adding an identity residual connection $y = F(x) + x$ increases the total number of learnable parameters compared to $y = F(x)$.

**3.** **True / False:** Two stacked $3 \times 3$ conv layers (stride 1) have the same effective receptive field ($5 \times 5$) as one $5 \times 5$ conv layer, while using fewer parameters and adding an extra non-linearity.

**4.** **True / False:** Batch Normalization introduces zero learnable parameters.

**5.** **True / False:** Double Descent shows that once a model crosses the interpolation threshold (0 training error), test error can decrease again in the over-parameterized regime.

**6.** **True / False:** In an RNN, Backpropagation Through Time (BPTT) shares the *same* weight matrices across every time step, summing gradients across all steps.

**7.** **True / False:** Word embeddings like Word2Vec (CBOW/Skip-gram) and GloVe assign different vectors to the same word depending on its sentence context (polysemy).

**8.** **True / False:** Self-attention connects any two positions in a sequence of length $N$ in $O(1)$ path length, unlike an RNN which takes $O(N)$ sequential steps, though self-attention costs $O(N^2)$ memory/compute in $N$.

**9.** **True / False:** In a Transformer Encoder block, Cross-Attention is used in every layer to attend to the decoder.

**10.** **True / False:** Positional encodings are only added at the decoder output layer, never to input embeddings.

**11.** **True / False:** In ViT, increasing patch size $P$ (for a fixed image size) decreases the number of patches $N = (H/P)(W/P)$ and reduces quadratic attention cost $O(N^2)$.

**12.** **True / False:** A standard deterministic Undercomplete Autoencoder guarantees a continuous, smooth latent space where any randomly sampled point $z \sim \mathcal{N}(0, I)$ decodes into a realistic sample.

**13.** **True / False:** In a VAE, without the KL divergence term in the loss, the encoder can collapse $\sigma \to 0$ and push $\mu$ far apart, behaving like a deterministic autoencoder that memorizes discrete points.

**14.** **True / False:** Fine-tuning with LoRA requires storing full optimizer states (momentum + variance) for all $W_0$ weights during AdamW training.

**15.** **True / False:** Knowledge distillation always requires the student and teacher networks to have identical layer counts and hidden dimensions.

---

## Answer Key & Concise Explanations

### Part A (MCQs)
1. **B** — $\lfloor (32 + 2(1) - 3)/2 \rfloor + 1 = \lfloor 31/2 \rfloor + 1 = 15 + 1 = 16$.
2. **B** — Balduzzi et al.: gradient spatial correlation decays exponentially with depth ($1/2^L$ for ReLU) unless skip connections preserve identity paths.
3. **B** — Depthwise separable convolution splits spatial filtering ($K\times K$ per channel) from cross-channel mixing ($1\times 1$).
4. **B** — Projection shortcut (`1x1` conv with `stride=2`) aligns both spatial size and channel count.
5. **B** — $1\times 1$ bottleneck reductions cut channel depth before expensive $3\times 3$ and $5\times 5$ spatial convolutions.
6. **A** — Freeze backbone features and train a new classification head to avoid overfitting small datasets.
7. **A** — Repeated Jacobian multiplication across $T$ steps causes exponential decay ($<1$) or explosion ($>1$).
8. **B** — Additive cell state update $c_t = f_t \odot c_{t-1} + i_t \odot \tilde{c}_t$ enables nearly linear gradient flow when $f_t \approx 1$.
9. **B** — GRU uses 3 gates (update, reset, candidate) and a single hidden state $h_t$.
10. **B** — Compressing an entire source sequence into one fixed-size vector creates the information bottleneck.
11. **A** — Bahdanau is additive ($v_a^\top \tanh(W_a s + U_a h)$); Luong is multiplicative ($s^\top W_a h$ or $s^\top h$).
12. **B** — If $q,k \sim \mathcal{N}(0,1)$, $\text{Var}(q\cdot k) = d_k$; scaling by $1/\sqrt{d_k}$ restores unit variance and healthy Softmax gradients.
13. **A** — Self-attention has no recurrence or convolution, so without positional encodings it is permutation-equivariant.
14. **B** — Causal mask blocks future tokens $j > i$ so predictions depend only on past/current tokens.
15. **A** — BERT = Encoder-only, bidirectional, MLM; GPT = Decoder-only, causal, next-token prediction.
16. **B** — $(224/16)\times(224/16) = 14\times 14 = 196$ patches; each patch has $16\times 16\times 3 = 768$ raw values.
17. **B** — ViTs lack built-in locality/translation equivariance and must learn spatial relations from larger data or pretraining.
18. **B** — Without bottleneck or regularization constraints, an overcomplete AE trivially copies input to output.
19. **B** — Writing $z = \mu + \sigma \odot \varepsilon$ makes $z$ a differentiable function of $(\mu, \sigma)$ while keeping noise in $\varepsilon$.
20. **B** — Minimizing negative ELBO = Reconstruction loss + KL divergence between approximate posterior $q_\phi(z|x)$ and prior $p(z)$.
21. **B** — LoRA freezes $W_0$ and learns low-rank $BA$ ($r \ll \min(d,k)$), cutting trainable params & optimizer states.
22. **A** — Soft teacher probabilities scaled by temperature $T$ reveal inter-class similarity structure ("dark knowledge").
23. **B** — 32 bits / 8 bits = $4\times$ memory reduction.
24. **A** — `eval()` switches BatchNorm to running stats and turns Dropout off.
25. **A** — ReLU zeros negative half-space, halving variance; factor $2/n_{\text{in}}$ preserves signal variance across layers.

### Part B (Match the Following)
- **Set 1:** 1-(c), 2-(a), 3-(b), 4-(e), 5-(d)
- **Set 2:** 1-(c), 2-(d), 3-(a), 4-(b), 5-(e)
- **Set 3:** 1-(c), 2-(a), 3-(b), 4-(d), 5-(e)
- **Set 4:** 1-(c), 2-(a), 3-(b), 4-(d), 5-(e)

### Part C (Fill in the Blanks)
1. **XOR**
2. **Mean Squared Error (MSE)**
3. **$1$**
4. **Softmax**
5. **lookahead** (predicted future)
6. **Layer Normalization** (`LayerNorm`)
7. **$2480$** — $4 \times (20 \times (10 + 20) + 20) = 4 \times 620 = 2480$ (Note: PyTorch `nn.LSTM` uses two bias vectors `b_ih` + `b_hh`, giving $4 \times (20\times 30 + 40) = 2560$; state your convention clearly in written exams!)
8. **$N \times N$**
9. **$64$** ($512 / 8$)
10. **Masked** (MLM), **next** (next-token)
11. **`[CLS]`** (class)
12. **L1**
13. **$\sigma^2$**
14. **$16{,}384$** — $r(d_{\text{in}} + d_{\text{out}}) = 8 \times (1024 + 1024) = 16{,}384$
15. **$j_{l-1}$** (cumulative stride up to layer $l-1$)

### Part D (True / False)
1. **True** — Identical weights receive identical gradients and stay locked forever.
2. **False** — Identity skip connection $y = F(x) + x$ adds 0 parameters (unless dimensions change and a projection is needed).
3. **True** — Two $3\times 3$ layers have $2 \times 9 C^2 = 18 C^2$ params vs $25 C^2$ for one $5\times 5$, plus an extra ReLU.
4. **False** — BatchNorm learns scale $\gamma$ and shift $\beta$ ($2C$ learnable parameters) in addition to running mean/var buffers.
5. **True** — Modern over-parameterized networks exhibit a second descent of test error beyond the interpolation peak.
6. **True** — Weight sharing across time steps means gradients from all steps accumulate onto the shared weights.
7. **False** — Word2Vec/GloVe produce static context-independent embeddings; contextual embeddings come from ELMo/BERT/Transformers.
8. **True** — Self-attention connects any pair directly in $O(1)$ hops at $O(N^2)$ pairwise cost.
9. **False** — Cross-attention is in the *Decoder* (attending to Encoder outputs); the Encoder uses self-attention only.
10. **False** — Positional encodings are added to the input embeddings at the bottom of the Encoder and Decoder (or applied as RoPE in attention).
11. **True** — Fewer patches $N$ drastically reduces $O(N^2)$ attention complexity at the cost of coarser spatial patches.
12. **False** — Deterministic AEs can leave "holes" in latent space; VAEs enforce a smooth continuous prior $\mathcal{N}(0,I)$ via KL regularization.
13. **True** — Without KL penalty, the VAE turns into a deterministic AE with $\sigma \to 0$ and disconnected point encodings.
14. **False** — $W_0$ is frozen, so AdamW only maintains optimizer states for the small low-rank matrices $A$ and $B$.
15. **False** — Student and teacher only need compatible output logit/task dimensions (or projection layers for intermediate feature matching), allowing much smaller students.
