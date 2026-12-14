# Deep Learning End-Semester Coding Exam Guide (60 Marks)

**Part I: System-Based Coding Examination** · **4 Coding Questions · 1 hr 30 min · 60% Weightage**
**Practice Notebook:** [DL_Practice_Coding_Exam.ipynb](DL_Practice_Coding_Exam.ipynb)

---

## Syllabus Coding Coverage (`Deep_Learning_EndSem_Syllabus.xlsx`)
1. **Forward & Backward Propagation + Optimizer Updates:** Manual gradients, `nn.Module` MLP, `zero_grad() -> forward -> loss -> backward -> step()`, `SGD`/`Momentum`/`NAG`/`AdaGrad`/`RMSProp`/`Adam`/`AdamW`, LR schedulers.
2. **Regularization & Weight Initialization:** `nn.init.kaiming_normal_` (ReLU), `nn.init.xavier_normal_` (Tanh/Sigmoid), `BatchNorm1d`/`2d`, `Dropout`, `weight_decay`, Early Stopping, `model.train()` vs `model.eval()`.
3. **CNN Output Dimensions, Receptive Fields & Residual/Separable Blocks:** `Conv2d` + `MaxPool2d` shape calculation, `ResidualBlock` with $1\times 1$ projection shortcut (`stride != 1` or `in_ch != out_ch`), `DepthwiseSeparableConv` (`groups=in_ch`).
4. **Text Representation (`BoW`, `TF-IDF`, `CBOW`):** Document-term Bag-of-Words matrix, TF-IDF weighting (`tf * log((1 + N) / (1 + df)) + 1`), and PyTorch CBOW context-averaging embedding model (`nn.Embedding` + `mean(dim=1)` -> `nn.Linear`).
5. **RNN / LSTM Sequence Processing & Attention:** `nn.Embedding`, `nn.LSTM(..., batch_first=True, bidirectional=True)`, attention pooling over sequence `(B, T, 2H)` (plus Bahdanau/Luong alignment).
6. **Transformers & Vision Transformers (ViT):** Scaled dot-product attention $\text{softmax}(QK^\top / \sqrt{d_k})V$ with causal upper-triangular mask (`-inf`), ViT `Conv2d` patch projection + `[CLS]` token + positional embedding.
7. **Transfer Learning, Autoencoders/VAEs & LoRA Adaptation:** Freezing backbone (`requires_grad = False`), replacing classifier head, Sparse/Undercomplete AE + VAE `reparameterize(mu, logvar)` + `MSE + KL` loss, `LoRALinear` low-rank adapter (`W_0 + (alpha/r) * B @ A`).

---

## Rapid PyTorch Shape & Boilerplate Cheat Sheet

```python
# 1. Exact Conv2d / Pool2d shape formula:
# H_out = (H_in + 2*P - K) // S + 1

# 2. Standard training & evaluation boilerplate:
model.train()
optimizer.zero_grad()
logits = model(xb)
loss = criterion(logits, yb)
loss.backward()
torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)  # optional for RNNs
optimizer.step()

model.eval()
with torch.no_grad():
    preds = model(x_val).argmax(dim=-1)

# 3. Transfer Learning head swap (ResNet):
for p in backbone.parameters():
    p.requires_grad = False
backbone.fc = nn.Linear(backbone.fc.in_features, num_classes)

# 4. VAE Reparameterization & Loss:
std = torch.exp(0.5 * logvar)
z = mu + std * torch.randn_like(std)
kl = -0.5 * torch.sum(1 + logvar - mu.pow(2) - logvar.exp())
```

---

## Common Coding Exam Pitfalls to Avoid
- Passing `Softmax` outputs into `nn.CrossEntropyLoss()` (it already applies `LogSoftmax` internally — always return raw **logits**).
- Forgetting `optimizer.zero_grad()` before `loss.backward()` (gradients accumulate across batches in PyTorch).
- Forgetting `model.eval()` and `with torch.no_grad():` during validation (keeps Dropout active and mutates BatchNorm running stats).
- Using `bias=True` before `BatchNorm` (redundant because BatchNorm immediately subtracts the mean and adds $\beta$).
- Using wrong `dim` in Softmax (`dim=-1` for attention scores; `dim=1` for `(B, C)` classification logits).
- Forgetting `batch_first=True` in `nn.LSTM` / `nn.GRU` when passing `(B, T, E)` tensors.
