# DL | Mid-Semester | Quiz | 2024 Batch

Test date: 14 October 2026  
Questions: 30 | Raw question XP total: 118  
Archived: 11 December 2026

[Original assessment](https://my.newtonschool.co/course/p2ldwy3iv8m9/assessment/6lnqk2779iqg) · [PDF](Mid_Sem_2026_Quiz_Solutions.pdf)

Question and option order are preserved. **Official answer** records the platform key. **Study note** gives a separate clarification or correction. Personal attempt scores are omitted.

## Quick answer key

| Question | Official answer | Topic |
| --- | --- | --- |
| [Q1](#question-1) | B | Chain rule |
| [Q2](#question-2) | C | Learning-rate instability |
| [Q3](#question-3) | A | SGD gradient variance |
| [Q4](#question-4) | A | Batch size and update counts |
| [Q5](#question-5) | A | Early stopping |
| [Q6](#question-6) | A | XOR and nonlinear hidden layers |
| [Q7](#question-7) | B | Overfitting |
| [Q8](#question-8) | B | Bias and variance |
| [Q9](#question-9) | B | Double descent |
| [Q10](#question-10) | A | Dropout |
| [Q11](#question-11) | A | L2 numerical update |
| [Q12](#question-12) | A | L1 numerical update |
| [Q13](#question-13) | B | BatchNorm at inference |
| [Q14](#question-14) | A | Adam moments |
| [Q15](#question-15) | A | Symmetric initialization |
| [Q16](#question-16) | D | Random initialization |
| [Q17](#question-17) | B | He initialization |
| [Q18](#question-18) | A | Xavier initialization |
| [Q19](#question-19) | A | Sobel polarity and ReLU |
| [Q20](#question-20) | A | Convolution parameter count |
| [Q21](#question-21) | A | Valid padding |
| [Q22](#question-22) | A | Feature-map interpretation |
| [Q23](#question-23) | B | Pooling and fine detail |
| [Q24](#question-24) | A | Receptive fields |
| [Q25](#question-25) | B | Pooling and shift equivariance |
| [Q26](#question-26) | D | Adaptive pooling and pretrained heads |
| [Q27](#question-27) | A | Gradient shattering: contradictory prompt |
| [Q28](#question-28) | B | Residual learning and degradation |
| [Q29](#question-29) | A | Inception bottlenecks |
| [Q30](#question-30) | B | Evaluation mode versus autograd |

<a id="question-1"></a>

## Question 1

**Chain rule · 2 raw XP**

Backpropagation computes the gradient of the loss with respect to a weight in an early layer primarily by repeatedly applying which calculus rule along the path from the output to that weight?

**A.** The product rule applied only at the output layer

**B.** The chain rule

**C.** Bayes’ rule applied to hidden-layer activations

**D.** The quotient rule applied to every weight

**Official answer: B**

**Source explanation:**

Backpropagation applies the chain rule through the computational graph. Local derivatives are combined to obtain each parameter’s effect on the loss. The product and quotient rules alone do not describe this propagation, and Bayes’ rule concerns probabilities.

<a id="question-2"></a>

## Question 2

**Learning-rate instability · 2 raw XP**

A model is trained with a learning rate that is far too large for the loss surface. What is the most likely observed behavior?

**A.** The loss decreases very slowly but steadily

**B.** The loss decreases smoothly and reaches the minimum faster than usual

**C.** The loss oscillates or diverges instead of decreasing steadily

**D.** The loss stays exactly constant throughout training

**Official answer: C**

**Source explanation:**

An excessively large learning rate causes each update to overshoot the minimum, producing oscillation or outright divergence rather than steady, smooth convergence. Slow steady decrease describes a rate that is too small, not too large, and a constant loss would mean no learning is happening at all.

<a id="question-3"></a>

## Question 3

**SGD gradient variance · 4 raw XP**

During training, Stochastic Gradient Descent (SGD) may continue to move back and forth around a region of low loss instead of following a smooth path directly toward the minimum. Which explanation best accounts for this behavior?

**A.** Each parameter update is based on the gradient from an individual training example, so the update direction can differ from the gradient of the complete dataset.

**B.** Each parameter update uses an unbiased estimate of the full-dataset gradient, so successive updates are expected to follow nearly identical directions.

**C.** SGD repeatedly evaluates the complete training set before updating the parameters, but random initialization causes fluctuations near the minimum.

**D.** SGD produces different parameter updates mainly because the objective function itself changes whenever a different training example is selected.

**Official answer: A**

**Source explanation:**

In SGD, each update is computed from a single training example. Although such gradients can provide useful estimates of the overall direction, individual examples may suggest noticeably different directions. This introduces gradient variance, producing a noisy optimization trajectory and possible oscillations near a minimum.

<a id="question-4"></a>

## Question 4

**Batch size and update counts · 4 raw XP**

A neural network is trained on 8,000 samples for 30 epochs using mini-batch SGD. The batch size is reduced from 400 to 40, while the learning rate, optimizer, dataset, and number of epochs remain unchanged. Assume every mini-batch causes one parameter update and that batches are sampled independently.

**A.** The model performs 10× more parameter updates over training, while each update is based on a gradient estimate with generally higher variance.

**B.** The model performs the same total number of updates, but the gradients become noisier because fewer samples contribute to each estimate.

**C.** The model performs 10× more updates per epoch, but averaging gradients over more updates makes each individual gradient estimate less variable.

**D.** The model performs 10× fewer updates per epoch, while the reduced batch size increases stochasticity and therefore gradient variance.

**Official answer: A**

**Source explanation:**

Reasoning:
With batch size 400:
$8000/400 = 20 \text{ updates/epoch}$
With batch size 40:
$8000/40 = 200 \text{ updates/epoch}$
So the number of updates rises from $20\times30=600$ to $200\times30=6000$, i.e. 10× more updates.
Because each gradient estimate now uses only 40 samples instead of 400, it generally has higher sampling variance, so the gradient is noisier.
This is harder because students must apply both update-count calculation and gradient-variance reasoning, while avoiding the tempting misconception that more updates automatically make each gradient estimate less noisy.

**Worked supplement:** Worked count: batch 400 gives 8000/400=20 updates per epoch, or 600 in 30 epochs. Batch 40 gives 200 per epoch, or 6000 total. For independent mean-gradient estimates at the same weights, variance scales approximately as 1/batch_size, so the smaller batch has roughly 10 times the variance.

<a id="question-5"></a>

## Question 5

**Early stopping · 2 raw XP**

What is the primary purpose of early stopping during neural network training?

**A.** To halt training once a monitored validation metric stops improving, reducing overfitting

**B.** To halt training once the training loss reaches exactly zero

**C.** To halt training after a fixed number of epochs regardless of performance

**D.** To halt training the first time the learning rate is reduced

**Official answer: A**

**Source explanation:**

Early stopping tracks a validation metric and halts training -- usually restoring the best-seen checkpoint -- once that metric stops improving, which helps prevent the model from continuing to fit noise in the training data at the expense of generalization. It is not tied to reaching zero training loss, a fixed epoch count, or a learning-rate event.

<a id="question-6"></a>

## Question 6

**XOR and nonlinear hidden layers · 4 raw XP**

A network uses several linear layers but no nonlinear activation. It receives only the two original binary inputs and must classify all four XOR cases using a threshold on one output. Training has converged but classification remains imperfect. Which change directly removes the representational limitation?

**A.** Add a hidden ReLU layer of sufficient width

**B.** Add wider linear layers while keeping all activations linear

**C.** Use smaller learning-rate steps while keeping the same model

**D.** Run additional epochs while keeping the same linear layers

**Official answer: A**

**Source explanation:**

A composition of linear layers is still linear. Thresholding its scalar output creates a linear decision boundary, which cannot separate XOR. A sufficiently wide nonlinear hidden layer can represent XOR. Width or depth alone without nonlinearities does not change the linear function class; changing optimization settings does not remove this representational limitation.

<a id="question-7"></a>

## Question 7

**Overfitting · 2 raw XP**

A model achieves 99% accuracy on training data but only 62% on the test set. Which phenomenon does this most likely indicate?

**A.** Underfitting

**B.** Overfitting

**C.** Data leakage in the test set

**D.** Vanishing gradients

**Official answer: B**

**Source explanation:**

A large train-test gap (99% vs 62%) is the classic signature of overfitting: the model has memorized training-specific patterns/noise instead of learning generalizable features. Underfitting would show poor performance on both sets.

<a id="question-8"></a>

## Question 8

**Bias and variance · 6 raw XP**

Question: Two classification models are evaluated across multiple training samples using a confusion matrix and metrics such as precision, recall, and classification error. Model A exhibits consistently similar error patterns across different training samples but maintains a relatively high average error rate. Model B achieves a lower average error rate, but its precision and recall fluctuate substantially across different training samples. Which statement most accurately characterizes the bias–variance properties of these models?

**A.** Model A has high variance, Model B has high bias

**B.** Model A has high bias, Model B has high variance

**C.** Both suffer equally from bias and variance

**D.** Model A is overfitting, Model B is underfitting

**Official answer: B**

**Source explanation:**

Consistent error across samples but high on average = systematic error = high bias. Error that fluctuates a lot with the sample = sensitivity to training data = high variance. This matches Model A -> high bias, Model B -> high variance.

<a id="question-9"></a>

## Question 9

**Double descent · 2 raw XP**

Test error vs. model complexity first decreases, then increases near the interpolation threshold, then decreases again with further complexity. This pattern is best described as:

**A.** The classical bias-variance tradeoff

**B.** Double descent

**C.** Gradient explosion

**D.** Early stopping behavior

**Official answer: B**

**Source explanation:**

This dip-spike-dip shape is precisely what distinguishes double descent from the classical single U-shaped bias-variance curve.

<a id="question-10"></a>

## Question 10

**Dropout · 2 raw XP**

What does applying dropout during training involve?

**A.** Randomly deactivating a subset of neurons on each training pass

**B.** Permanently removing a fraction of the weights

**C.** Reducing the learning rate at fixed intervals

**D.** Removing outlier data points before training

**Official answer: A**

**Source explanation:**

Dropout works by randomly zeroing out a fraction of neurons/activations on each forward pass during training, forcing the network not to rely on any single path.

<a id="question-11"></a>

## Question 11

**L2 numerical update · 4 raw XP**

A neural network uses L2 regularization, where the loss function is:

J(w) = J_data(w) + λ Σw²

For a particular weight, w = 2.0, the gradient from the data-loss term is −0.6. If the learning rate is 0.1 and the L2 regularization coefficient λ = 0.05, what will be the value of this weight after one gradient-descent update?

**A.** 2.04

**B.** 2.05

**C.** 1.96

**D.** 1.94

**Official answer: A**

**Source explanation:**

egularized gradient = -0.6 + 2(λ)(w) = -0.6 + 2(0.05)(2) = -0.4
Updated weight = w - η(gradient) = 2 - 0.1(-0.4) = 2.04
Therefore, the updated weight is 2.04.

**Worked supplement:** Worked update: dJ/dw = -0.6 + 2(0.05)(2) = -0.4. Therefore w_new = 2 - 0.1(-0.4) = 2.04. The factor 2 follows from the stated lambda * sum(w^2) convention.

<a id="question-12"></a>

## Question 12

**L1 numerical update · 4 raw XP**

A neural network is trained using L1 regularization with a learning rate of 0.1 and regularization strength λ = 0.05. Consider two weights:

w₁ = 1.5, with data-loss gradient = −0.4

w₂ = −0.8, with data-loss gradient = +0.3

For L1 regularization, the regularization term contributes +λ for a positive weight and −λ for a negative weight during the update.

After one gradient-descent step, which pair of updated weights is correct?

**A.** w₁ = 1.535, w₂ = −0.825

**B.** w₁ = 1.545, w₂ = −0.835

**C.** w₁ = 1.535, w₂ = −0.835

**D.** w₁ = 1.545, w₂ = −0.825

**Official answer: A**

**Source explanation:**

Reasoning:
For w₁, the effective update uses:
−0.4 + 0.05 = −0.35
Therefore:
w₁ = 1.5 − 0.1(−0.35) = 1.535
For w₂, because the weight is negative:
0.3 − 0.05 = 0.25
Therefore:
w₂ = −0.8 − 0.1(0.25) = −0.825
Hence, the correct pair is:
A. w₁ = 1.535, w₂ = −0.825

**Worked supplement:** Worked update: g1=-0.4+0.05=-0.35; w1_new=1.5-0.1(-0.35)=1.535. g2=0.3-0.05=0.25; w2_new=-0.8-0.1(0.25)=-0.825.

<a id="question-13"></a>

## Question 13

**BatchNorm at inference · 4 raw XP**

During normal inference, which statistics does Batch Normalization typically use?

**A.** Mean and variance calculated from each prediction batch

**B.** Running mean and variance collected during model training

**C.** Fixed mean and variance selected before model training

**D.** Mean and variance calculated from the final model output

**Official answer: B**

**Source explanation:**

During normal inference, Batch Normalization typically uses running estimates of the mean and variance collected during training.

<a id="question-14"></a>

## Question 14

**Adam moments · 6 raw XP**

Two parameters in a neural network experience different gradient histories during training. Parameter w1 consistently receives gradients with large magnitudes, while parameter w2 receives smaller and more variable gradients. Adam keeps moving averages of both the gradients and squared gradients separately for each parameter.

**A.** Adam uses the average gradient to retain directional information and the squared-gradient average to scale each parameter’s effective update size.

**B.** Adam uses the average gradient to control update magnitude and the squared-gradient average to determine each parameter’s preferred update direction.

**C.** Adam uses the average gradient to combine parameter histories and the squared-gradient average to enforce nearly identical updates across parameters

**D.** Adam uses the average gradient mainly for recent-step information and the squared-gradient average to decide whether momentum should influence the update

**Official answer: A**

**Source explanation:**

Adam keeps two running statistics for each parameter. The average gradient captures the general direction in which the parameter has been moving, similar to momentum. The average of squared gradients reflects how large the recent gradients have been and is used to scale the step size for that specific parameter.

<a id="question-15"></a>

## Question 15

**Symmetric initialization · 4 raw XP**

A multilayer neural network is initialized such that every neuron within a hidden layer has the same non-zero weight values and the same bias. The training data contain diverse input patterns, and the optimizer updates parameters normally.

Which statement best explains why this initialization can still prevent the hidden neurons from learning diverse features?

**A.** Neurons with identical initial parameters process the same inputs similarly and receive matching gradient updates, so their parameters remain synchronized during training.

**B.** Neurons with identical initial parameters process different samples independently, but the optimizer gradually forces their parameters toward a common solution

**C.** Neurons with identical initial parameters initially behave similarly, but differences in training samples are sufficient to make their gradient updates become independent.

**D.** Neurons with identical initial parameters receive similar activations, but nonlinear activation functions automatically create enough variation to break the symmetry

**Official answer: A**

**Source explanation:**

If neurons in the same layer begin with identical weights and biases, they compute the same transformation of the input. During backpropagation, they also receive the same gradient information, so their parameters are updated in the same way.
Therefore, the neurons remain symmetric and learn essentially the same feature instead of different features. This is why random initialization is generally used to break symmetry.

> **Study note:** The symmetry argument assumes identical relevant incoming and outgoing pathways and matching gradient updates. Identical incoming weights alone need not remain identical if downstream weights or other symmetry-breaking effects differ.

<a id="question-16"></a>

## Question 16

**Random initialization · 4 raw XP**

Why are different neurons normally initialized with different random weights?

**A.** To make all neurons begin with identical output values

**B.** To remove the need for nonlinear activation functions

**C.** To guarantee the initial training loss is zero

**D.** To let different neurons learn different feature representations

**Official answer: D**

**Source explanation:**

Different random weights break symmetry, allowing different neurons to learn different feature representations.

<a id="question-17"></a>

## Question 17

**He initialization · 4 raw XP**

Why does He initialization use a larger weight variance than Xavier initialization for ReLU layers?

**A.** ReLU doubles the magnitude of every positive activation value.

**B.** ReLU discards negative activations, which reduces signal variance.

**C.** ReLU requires positive biases to maintain nonzero gradients.

**D.** ReLU normalizes each activation using the batch variance.

**Official answer: B**

**Source explanation:**

ReLU sets negative pre-activations to zero, causing some signal loss. He initialization uses a larger variance to compensate for this effect.

> **Study note:** The usual He variance is 2/fan_in. Comparing it with Xavier depends on fan_in and fan_out; for equal-width layers Xavier variance is 1/fan_in. ReLU roughly halves the second moment under a symmetric pre-activation distribution; its nonzero mean means variance and second moment should not be conflated.

<a id="question-18"></a>

## Question 18

**Xavier initialization · 4 raw XP**

In a deep neural network using tanh activations, Xavier initialization chooses the initial weight scale based on the number of inputs and outputs of a layer. Which statement best explains the purpose of this choice?

**A.** It helps keep the variance of activations and gradients reasonably stable across layers, reducing the risk of vanishing or exploding signals.

**B.** It forces all neurons in a layer to begin with nearly identical outputs, reducing random fluctuations during the first few training steps.

**C.** It increases the magnitude of weights in deeper layers so that weak gradients can be amplified as they move backward through the network

**D.** It ensures that each layer receives zero-mean activations regardless of the input distribution, removing the need for normalization methods.

**Official answer: A**

**Source explanation:**

Xavier initialization selects the weight variance so that the scale of signals is not drastically amplified or reduced as they pass through successive layers. This helps both forward activations and backward gradients remain in a useful range, especially with activations such as tanh or sigmoid-like functions.
Bloom’s Level: Understand — the student must explain the purpose of Xavier initialization rather than calculate the initialization values.

<a id="question-19"></a>

## Question 19

**Sobel polarity and ReLU · 6 raw XP**

Consider a single-channel grayscale image I containing a sharp horizontal boundary where the top half of the image consists of bright pixels (value = 200) and the bottom half consists of dark pixels (value = 20).

A 2D convolutional layer applies the following 3×3 kernel K to this image (using standard 2D cross-correlation without flipping, stride = 1, bias = 0):

K =

| 1 | 2 | 1 |
| --- | --- | --- |
| 0 | 0 | 0 |
| -1 | -2 | -1 |

Immediately following this convolution, the resulting feature map is passed through a ReLU activation function: ReLU(z) = max(0, z).

An engineer analyzes the activation output at pixels directly along the horizontal edge boundary. Which of the following best describes the output behavior of the feature map, and what underlying property of the filter/activation interaction causes it?

**A.** The ReLU feature map produces strong positive activation values along the horizontal boundary when transitioning from top (bright) to bottom (dark), but outputs exactly zero when transitioning from top (dark) to bottom (bright) due to filter polarity.

**B.** The filter acts as a vertical edge detector (Gx), so it outputs zero along the horizontal boundary regardless of brightness direction before or after ReLU. So it should be used in early layers of the network to detect high level features before we pass the feature maps to the next layer.

**C.** The filter output produces identical non-zero activation magnitudes for both top-to-bottom bright-to-dark and dark-to-bright transitions, as ReLU preserves absolute magnitude differences.

**D.** The filter smoothing row [1, 2, 1] cancels out the gradient computation along the boundary, producing zero activation across the entire output feature map.

**Official answer: A**

**Source explanation:**

Because the filter gives a positive sign for top-to-bottom bright-to-dark transitions and a negative sign for dark-to-bright transitions, the ReLU function clips the negative output to zero. As a result, the feature map fires strongly for one edge direction but completely ignores the opposite direction.

**Worked supplement:** Numerical check: a boundary patch with top row 200 and bottom row 20 gives (1+2+1)(200) - (1+2+1)(20) = 720. Reversing the contrast gives -720, which ReLU maps to zero. Uniform regions give zero before ReLU.

<a id="question-20"></a>

## Question 20

**Convolution parameter count · 4 raw XP**

The stride of a convolutional layer is changed from 1 to 2 while the kernel size and channel counts stay the same. What happens to the number of learnable parameters?

**A.** It stays the same

**B.** It halves

**C.** It doubles

**D.** It drops to a quarter

**Official answer: A**

**Source explanation:**

The number of parameters (kernel weights and biases) depends only on the kernel size and channel counts. Stride changes how many positions the same weights are applied at, which affects the output size, not the parameter count.

<a id="question-21"></a>

## Question 21

**Valid padding · 4 raw XP**

In a convolution, what does “valid” padding mean?

**A.** No padding; only fully-fitting kernel positions are kept

**B.** Padding is chosen so the output size equals the input size

**C.** Padding is added only on the right and bottom edges

**D.** The input is mirrored at its edges before convolving

**Official answer: A**

**Source explanation:**

A “valid” convolution uses no padding and keeps only the positions where the whole kernel lies inside the input, so the output is smaller than the input. The second option describes “same” padding, and the last describes reflection padding.

<a id="question-22"></a>

## Question 22

**Feature-map interpretation · 4 raw XP**

A CNN applies the same learned filter across an entire image. In the resulting feature map, locations P and Q have activation values of 8.2 and 0.4, respectively. Assume the same activation function and no normalization is applied between the convolution and the feature map.A researcher makes four interpretations of these observations. Which interpretation is the most technically justified?

**A.** The image region corresponding to P matches the pattern represented by the filter more strongly than the region corresponding to Q.

**B.** The image region corresponding to P necessarily contains greater pixel intensity than the region corresponding to Q.

**C.** The image region corresponding to P contains more visual information because its feature-map value is numerically larger.

**D.** The image region corresponding to P contributes more strongly to every later CNN layer because its activation value is larger.

**Official answer: A**

**Source explanation:**

A feature-map value indicates how strongly the local input region responds to the particular learned filter. Therefore, the larger activation at P provides evidence that the local pattern around P matches the feature detected by that filter more strongly.

<a id="question-23"></a>

## Question 23

**Pooling and fine detail · 4 raw XP**

You are analyzing a Convolutional Neural Network (CNN) trained to detect subtle, low-contrast structural cracks in industrial machinery images. During testing, you notice that while the model correctly localizes the region of interest, it frequently fails to detect fine line boundaries, causing the bounding boxes to collapse or miss the precise edges of the crack. 
Assuming the input resolution and convolutional layer stride remain fixed, which of the following modifications to the pooling strategy is most likely to resolve this issue, and why?

**A.** Replace Max Pooling with Average Pooling, because Average Pooling preserves extreme feature values (brightest/darkest pixels) that define sharp edges.

**B.** Replace Max Pooling with Average Pooling, because Average Pooling retains background texture information and smoothes features, preventing the loss of continuous fine-grained edge structures.

**C.** Increase the stride of the Max Pooling layer, because a higher stride reduces spatial dimensions more aggressively and highlights high-frequency details.

**D.** Retain Max Pooling but increase the pool size (e.g., from 2x2 to 4x4), because larger receptive fields capture global context better, which helps refine small edge details.

**Official answer: B**

**Source explanation:**

Average Pooling computes the mean of the feature map region, preserving background texture and smoother gradient transitions, which helps retain continuous fine-line structures.
Max Pooling selects only the maximum activation value within a window, discarding all other spatial and context information. For very fine or subtle features (like faint cracks), Max Pooling can lead to spatial information loss or noise sensitivity, making boundary edges jagged or discontinuous.

> **Study note:** The official best choice is B among these options, but it is a task-dependent proposal, not a guarantee. Average pooling can attenuate faint thin features, and max pooling can retain strong edge responses. Both downsample and discard spatial detail; validate the pooling choice on held-out crack images. Increasing stride or pool size usually loses still more fine spatial detail.

<a id="question-24"></a>

## Question 24

**Receptive fields · 4 raw XP**

A CNN contains several stacked convolutional layers with 3 × 3 kernels and stride 1. A neuron in an early layer responds to a small local edge, while a neuron in a deeper layer responds to a larger structure such as part of an object.

**A.** The deeper neuron depends indirectly on a larger region of the original image because successive convolutional layers expand its effective receptive field.

**B.** The deeper neuron receives a larger kernel automatically because kernel size increases as information passes through successive convolutional layers.

**C.** The deeper neuron observes the entire image because stacking convolutional layers removes the locality imposed by the earlier convolution operations.

**D.** The deeper neuron responds to larger structures mainly because deeper layers contain more filters, even though each neuron sees the same input region as earlier layers.

**Official answer: A**

**Source explanation:**

Each convolutional neuron initially sees only a local region. But when convolutional layers are stacked, a neuron in a deeper layer depends on several neurons from the previous layer, and each of those already depends on a local region of the original image. Therefore, the effective receptive field grows with depth.

> **Study note:** Stacking layers expands the theoretical receptive field; the effective influence within that field can be nonuniform and smaller. For L stride-one 3x3 layers without dilation, the theoretical field is (1 + 2L) by (1 + 2L).

<a id="question-25"></a>

## Question 25

**Pooling and shift equivariance · 4 raw XP**

A convolutional stack is equivariant to interior shifts until a 2×2 max-pool with stride 2. Moving a small pattern one pixel changes the final score. Which analysis best explains the change?

**A.** Shared kernels relearn filters separately at every shifted location.

**B.** Stride-two pooling samples a different phase after a one-pixel shift.

**C.** The max operator averages every feature map across all positions.

**D.** Horizontal translation changes the learned convolution weights at test time.

**Official answer: B**

**Source explanation:**

Stride-two pooling downsamples on a fixed spatial grid. A one-pixel translation changes alignment with that grid, so the pooled representation need not be a translated copy.

<a id="question-26"></a>

## Question 26

**Adaptive pooling and pretrained heads · 4 raw XP**

A pretrained VGG-style model has a fixed fully connected head sized for a 7×7 feature grid. Inputs must remain 160×160, and the learned head weights must be reused. Which modification makes tensor dimensions compatible?

**A.** Apply global average pooling to 1×1 and keep the original dense matrix.

**B.** Resize the feature map to 14×14 before the original dense matrix.

**C.** Add a 3×3 convolution before flattening, then keep the same dense matrix.

**D.** Adaptively pool the feature map to 7×7 before the unchanged dense head.

**Official answer: D**

**Source explanation:**

The original dense head expects a flattened feature vector from a 7×7 grid. Adaptive pooling can provide that spatial size while retaining the pretrained dense weights; it does not guarantee unchanged accuracy.

<a id="question-27"></a>

## Question 27

**Gradient shattering: contradictory prompt · 4 raw XP**

An experiment cannot change depth, width, data, or add skip paths. Which intervention/change most directly targets gradient shattering as proposed for deep plain networks?

**A.** Add an additive identity bypass around transformation blocks so gradient covariance remains well-conditioned at extreme depths.

**B.** Expand minibatch sample size across training iterations so gradient direction variance remains stable across deep layers.

**C.** Raise dropout probability across intermediate feature maps so activation noise remains balanced along deep paths.

**D.** Reduce step learning rate during optimization steps so weight magnitude updates remain small across successive epochs.

**Official answer: A**

**Source explanation:**

Adding an identity shortcut (e.g., y = f(x) + x) fundamentally changes the backpropagation path.
Linear Path Propagation: The constant identity term guarantees that a clean, un-multiplied linear pathway exists directly from the loss back to any intermediate layer.
Covariance Impact: Instead of decaying exponentially, the gradient covariance in residual-style architectures decays sublinearly depending on scaling factors). This preserves spatial correlation and keeps the covariance matrix well-conditioned even at extreme depths.

> **Study note:** CONTRADICTORY SOURCE QUESTION: the stem explicitly forbids adding skip paths, but official option A adds an identity bypass. Therefore A violates the stated constraint. None of B-D is the stated architectural remedy for gradient shattering. A would be appropriate if the no-skip-path restriction were removed. Preserve A as the official key only; the literal question has no valid listed answer.

<a id="question-28"></a>

## Question 28

**Residual learning and degradation · 6 raw XP**

A researcher observes that increasing the depth of a plain CNN eventually increases its training error, whereas a ResNet of comparable depth continues to optimize effectively. Which interpretation best explains this behavior?

**A.** Residual connections preserve earlier representations while allowing deeper layers to learn additional transformations, thereby reducing the risk that useful information is progressively lost across many nonlinear layers.

**B.** Residual connections reformulate the desired transformation relative to the block input, making it easier for added layers to represent mappings close to an identity transformation when substantial modification is unnecessary.

**C.** Residual connections provide an alternative route for activations and gradients, making the optimization landscape smoother and ensuring that deeper networks converge toward solutions at least as accurate as shallower networks.

**D.** Residual connections combine transformed and untransformed representations at each block, enabling deeper networks to reuse previously extracted features rather than repeatedly reconstructing them through successive convolutional operations.

**Official answer: B**

**Source explanation:**

ResNet does not require every added block to learn a completely new mapping from scratch. Instead, the block learns a transformation relative to its input.
If the extra layers are not useful, the residual part can become very small, so the block behaves nearly like an identity mapping. This prevents unnecessary deeper layers from degrading the already useful representation.
That is why B best explains why ResNet can optimize very deep networks more effectively than a plain CNN.
The other options mention valid benefits of skip connections, but they do not explain the degradation problem as directly as option B.

<a id="question-29"></a>

## Question 29

**Inception bottlenecks · 4 raw XP**

You are designing a custom lightweight computer vision architecture inspired by the GoogLeNet (Inception v1) module. Your goal is to process an input feature map of shape 56 × 56 × 256 through a naive multi-scale feature extractor that applies 1×1, 3×3, and 5×5 convolutions in parallel, followed by a 3×3 max pooling branch. 
However, running 3×3 and 5×5 convolutions directly on 256 input channels requires a massive number of floating-point operations (FLOPs).
To redesign this naive block into a computationally efficient Inception module without dropping spatial resolution or reducing the number of parallel branches, which architectural construction should you implement?

**A.** Insert 1×1 convolutions with fewer filters (e.g., 64) before the 3×3 and 5×5 convolutions, and after the 3×3 max pooling layer, to reduce input channel depth before heavy spatial operations.

**B.** Replace all 3×3 and 5×5 2D spatial convolutions with 1×1 3D depthwise convolutions, then concatenate their feature maps along the spatial dimension.

**C.** Place a single 3×3 average pooling layer at the very beginning of the block to downsample spatial dimensions (56×56 → 28×28) before feeding the feature map into all parallel convolutional branches.

**D.** Append 1×1 convolutions immediately after the 3×3 and 5×5 convolutions to shrink output channel depth back down to match the input channel depth.

**Official answer: A**

**Source explanation:**

The core innovation of the Inception module (GoogLeNet) is the use of 1 x 1 convolutions as bottleneck layers for dimensionality reduction. Placing a 1 x 1 convolution before high-cost spatial convolutions (3 x 3 and 5 x 5) reduces the channel depth (e.g., from 256 down to 64), dramatically cutting the total FLOPs. For the max pooling path, the 1 x 1 convolution is placed after pooling to compress the channel depth of the pooled output.

<a id="question-30"></a>

## Question 30

**Evaluation mode versus autograd · 6 raw XP**

The following code shows an evaluation loop for a trained custom PyTorch model containing nn.Dropout and nn.BatchNorm2d layers. The team wrote the following code to compute test loss:

```python
import torch

def evaluate_model(model, test_loader, criterion):
    # Set evaluation mode
    model.eval()
    total_loss = 0.0
    for inputs, labels in test_loader:
        # Forward pass
        outputs = model(inputs)
        loss = criterion(outputs, labels)
        total_loss += loss.item()
    return total_loss / len(test_loader)
```

Evaluate this evaluation function. What is the main issue with this implementation, and how will it affect execution?

**A.** model.eval() disables gradient tracking, so calling loss.item() will raise a RuntimeError because the gradient history was not calculated.

**B.** The code unnecessarily tracks gradient history, leading to high memory consumption and slower execution during inference.

**C.** model.eval() freezes model weights, but nn.BatchNorm2d will still continue to compute and update its running mean and variance statistics on the test data.

**D.** model.eval() only affects top-level layers; child sub-modules like nn.Dropout inside custom sub-networks will remain in training mode unless .eval() is called on them individually.

**Official answer: B**

**Source explanation:**

Calling model.eval() changes the behavior of layers like nn.Dropout (deactivates dropping) and nn.BatchNorm2d (uses stored running stats instead of batch stats). However, model.eval() does NOT stop PyTorch from tracking gradients or building the autograd computation graph. To disable gradient computation and save memory/GPU VRAM during evaluation, you must wrap the loop in with torch.no_grad(): or torch.inference_mode()

> **Study note:** model.eval() recursively changes Dropout/BatchNorm behavior; torch.no_grad() or torch.inference_mode() separately disables autograd. This loop builds a graph for each forward pass, but without retained references it does not necessarily accumulate every batch graph. Also, averaging batch means equally can misweight a smaller final batch; weight losses by batch size for a true sample mean.
