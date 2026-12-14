# Deep Learning Course Repository

This repository contains all organized lecture notes, worksheets, interactive HTML visualizations, and Jupyter/Google Colab lab notebooks for the **Deep Learning Course (Semester 5)**.

All materials have been categorized into dedicated folders and cross-referenced module-by-module so you can easily find everything without scrolling through chat history or cloud storage.

---

### 🔗 Course References

* 📂 **[DL Notes Google Drive](https://drive.google.com/drive/folders/1dFwGfgOvE9a-1veKjbuvSMYV3qb5Swe5)** — Official lecture slides, reading notes, and worksheets.
* 📓 **[DL Lab Notebooks Google Drive](https://drive.google.com/drive/folders/1cb0M-aseFx7djB3bF0OrtyB14QLSfaaV)** — Official lab notebooks and reference solutions.
* 🐙 **[Ashwin Tewary DL Worksheets GitHub](https://github.com/ashwin-tewary/dl-worksheets)** — Official lecture presentation sheets, numerical practice sheets, and interactive tools by Ashwin Tewary.
* 🌐 **[Ashwin Tewary Interactive Presentations Portal](https://ashwin-tewary.github.io/dl-worksheets/)** — Interactive browser-based presentation and practice sheets (CNNs, Receptive Fields, ResNet, Transfer Learning, RNNs, Text Representations, Attention).
* 🐙 **[Newton Deep Learning Labs GitHub](https://github.com/sparshbansal-newton/deep-learning-labs)** — Course lab repository by Sparsh Bansal with notebooks and interactive labs.
* 🐙 **[Kartik Gupta DL Worksheets GitHub](https://github.com/kartikgupta98/dl-worksheets)** — Interactive worksheets, backpropagation explorables, LSTM/GRU, Transformers, and Flagged or Fraud Kaggle competition materials.
* 🐙 **[Arun Chauhan CNN Field Lab GitHub](https://github.com/arunchauhan-coder/cnn-interactive-worksheet)** — Interactive CNN Field Lab worksheet ([Live Portal](https://arunchauhan-coder.github.io/cnn-interactive-worksheet/)).

---

### Directory Structure

```text
DL/
├── 01_Notes/                  # Lecture slides (.pptx), research papers & comprehensive study notes
├── 02_Worksheets/             # Worksheets 01 to 13 & Contest Technique Cards (PDFs & interactive HTMLs)
│   └── Solved and Markdowns/  # Solved worksheet answer keys & markdown guides
├── 03_HTML_Visualizations/    # Web-based explorables, interactive tools, & visual analogies
│   └── Ashwin_Tewary_Presentations/ # Complete offline interactive presentations (CNN, ResNet, RNN, Text, Attention)
├── 04_Notebooks/              # Complete Jupyter & Google Colab curriculum (Labs 00 through 20 + Contests)
│   ├── Lab_00_PyTorch_Basics/                           # (includes Solved/ & Practice_PyTorch.ipynb)
│   ├── Lab_01_Perceptrons_and_XOR/                       # (includes Solved/)
│   ├── Lab_02_Activation_Functions/                      # (includes Solved/)
│   ├── Lab_03_ReLU_ELU_Softmax_and_Autograd/             # (includes Solved/)
│   ├── Lab_04_Loss_Functions/                            # (includes Solved/)
│   ├── Lab_05_nn_Module_and_Pipelines/                   # (includes Solved/)
│   ├── Lab_06_Gradient_Descent_and_DataLoaders/          # (includes Solved/)
│   ├── Lab_07_The_Optimizer_Zoo/                         # (includes Solved/)
│   ├── Lab_08_Face_Recognition_MLP_Pipeline/             # (includes Solved/)
│   ├── Lab_09_Overfitting_Underfitting_and_Regularization/ # (includes Solved/ & Exercises/)
│   ├── Lab_10_ANN_Fashion_MNIST_CPU_vs_GPU_and_Scaling/ # (includes Solved/)
│   ├── Lab_11_Hyperparameter_Tuning_with_Optuna/        # Optuna Bayesian hyperparameter search (Fashion-MNIST, Faces, QuickDraw + Solved/)
│   ├── Lab_12_Weight_Initialization/                    # Guided code worksheet & classroom Colab for weight initialization
│   ├── Lab_13_CNN_Fashion_MNIST/                        # CNN architecture, spatial filters & PyTorch shape tracing
│   ├── Lab_14_CNN_CIFAR10_and_Optuna/                   # CIFAR-10, KMNIST & SVHN Residual CNN + Optuna tuning (includes Solved/)
│   ├── Lab_15_CNN_Architectures/                        # LeNet-5, AlexNet, VGG-16, GoogLeNet/Inception & ResNet from scratch
│   ├── Lab_16_RNN_and_Sequence_Modelling/               # Sequence modelling & RNN labs (PyTorch & Keras)
│   ├── Lab_17_LSTM_and_Language_Modelling/              # LSTM next-word predictor lab
│   ├── Lab_18_NLP_and_Text_Preprocessing/               # Tokenization, embeddings & NLP preprocessing notebooks
│   ├── Lab_19_Transformers_and_BERT/                    # BERT spam classification & Transformer fine-tuning
│   ├── Lab_20_Autoencoders_and_ViT/                     # Autoencoders & Vision Transformers (ViT) labs
│   ├── Kaggle_Competition_01_Flagged_or_Fraud_14_Sep_2026/ # In-class Kaggle competition, dataset & solution
│   │   └── Materials/                                  # Instructor card code, reference solutions, and guides
├── 05_Exam_Prep/              # End-Semester Exam Pattern, Official PDFs, Past Quizzes & Prep Banks
│   ├── Official_Syllabus/                            # Official Structure, Syllabus & Topic Tree PDFs
│   ├── Past_Assessments/                             # All 3 DL quiz entries: 61 questions, official keys & worked explanations
│   ├── endsem.txt                                    # Official End-Sem exam pattern, 60/40 split & syllabus units
│   ├── DL_Practice_Coding_Exam.ipynb                 # 60-mark System-Based Coding Exam prep (7 PyTorch/NLP problems + solutions)
│   ├── DL_Practice_Coding_Exam_Guide.md              # Coding exam checklist, PyTorch boilerplate & pitfalls
│   ├── DL_Practice_Objective_Bank.pdf                # Section A (MCQ, Match, Fill-in-the-blanks, T/F) + Answer Key (.md/.pdf)
│   └── DL_Practice_Subjective_and_Numerical_Bank.pdf # Section B (24 derivations + 18 numericals) + Answer Key (.md/.pdf)
├── docs/                      # Course documentation, End-Sem master guide & deep dives
│   ├── 00_DL_EndSem_Master_Study_Guide.md          # Master End-Sem study guide (Units 1–8 + AI Engineering, formulas & links)
│   ├── CNN_and_Receptive_Fields_Deep_Dive_Guide.md # Comprehensive guide on CNNs, kernel math, and receptive fields
│   ├── DSA_Core_Interview_Questions_Guide.md       # Teacher's Priority DSA / LeetCode Guide (Two Sum, Stock, Parens, Intervals, Islands)
│   └── L1_and_L2_Loss_Deep_Dive_Guide.md           # Master guide on L1 (MAE) vs. L2 (MSE) Loss, Gradients, MLE & Outliers
└── scripts/                   # Workflow scripts for setup and syncing
    ├── launch_jupyter.sh              # Automated .venv and JupyterLab launcher
    ├── update_all_worksheets.sh       # Master sync for all 4 GitHub instructor repos (Ashwin, Kartik, Sparsh, Arun)
    ├── update_ashwin_presentations.sh # Force-sync & serve Ashwin Tewary's presentations
    └── update_kartik_worksheets.sh    # Force-sync & serve Kartik Gupta's worksheets
```

---

## Course Module Map

### Module 1: Perceptrons, Linear Separability & Shallow Networks
*Understanding biological neuron analogies, the Perceptron learning rule, linear decision boundaries, and why hidden layers are needed to solve XOR.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_00_Orientation_Deep_Learning_Intro_and_Roadmap.pptx](01_Notes/Lecture_00_Orientation_Deep_Learning_Intro_and_Roadmap.pptx) | Lecture 0 orientation slides: Deep Learning course intro and roadmap |
| **Notes** | [Lecture_01_Perceptron_to_Shallow_Networks.pdf](01_Notes/Lecture_01_Perceptron_to_Shallow_Networks.pdf) | Slide deck covering neurons, weights, biases, and thresholding |
| **Worksheet** | [Worksheet_01_From_Perceptron_to_Shallow_Networks.pdf](02_Worksheets/Worksheet_01_From_Perceptron_to_Shallow_Networks.pdf) | Worksheet 01 on perceptrons and labelled shallow networks |
| **Lab Notebook** | [Lab_00_PyTorch_Coding_Demonstration.ipynb](04_Notebooks/Lab_00_PyTorch_Basics/Lab_00_PyTorch_Coding_Demonstration.ipynb) | Lab 0: PyTorch tensor fundamentals demonstration |
| **Lab Notebook (Solved)** | [Lab_00_PyTorch_Coding_Demonstration_Solved.ipynb](04_Notebooks/Lab_00_PyTorch_Basics/Solved/Lab_00_PyTorch_Coding_Demonstration_Solved.ipynb) | Lab 0: Fully solved and executed key |
| **Lab Notebook** | [Lab_00_PyTorch_Classroom_Demonstration.ipynb](04_Notebooks/Lab_00_PyTorch_Basics/Lab_00_PyTorch_Classroom_Demonstration.ipynb) | Lab 0: Classroom PyTorch tensor creation and GPU acceleration |
| **Practice Notebook** | [Practice_PyTorch.ipynb](04_Notebooks/Lab_00_PyTorch_Basics/Practice_PyTorch.ipynb) | Quick PyTorch tensor rank, shape & operations scratchpad |
| **Lab Notebook** | [Lab_01_Part_1_XOR_Problem_Why_We_Need_Hidden_Layers.ipynb](04_Notebooks/Lab_01_Perceptrons_and_XOR/Lab_01_Part_1_XOR_Problem_Why_We_Need_Hidden_Layers.ipynb) | Demonstrating linear inseparability of XOR |
| **Lab Notebook** | [Lab_01_Part_2_Shallow_Neural_Networks_1D.ipynb](04_Notebooks/Lab_01_Perceptrons_and_XOR/Lab_01_Part_2_Shallow_Neural_Networks_1D.ipynb) | Shallow neural networks on 1D continuous functions |
| **Lab Notebook** | [Lab_01_Part_3_XOR_Problem_Perceptron_to_MLP.ipynb](04_Notebooks/Lab_01_Perceptrons_and_XOR/Lab_01_Part_3_XOR_Problem_Perceptron_to_MLP.ipynb) | Lab 1: AND/OR gates with single perceptron and XOR with MLP |

---

### Module 2: Activation Functions & Update Rules
*Deep dive into non-linear activations: Sigmoid, Tanh, ReLU, Leaky ReLU, ELU, and Softmax, alongside weight update math.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_02_Activation_Functions_UAT_and_Network_Capacity.pptx](01_Notes/Lecture_02_Activation_Functions_UAT_and_Network_Capacity.pptx) | Lecture 2 slides: Activation functions, Universal Approximation Theorem & network capacity |
| **Worksheet** | [Worksheet_02_Activation_Function_and_Update_Rule.pdf](02_Worksheets/Worksheet_02_Activation_Function_and_Update_Rule.pdf) | Worksheet 02: Mathematical derivations of activation gradients |
| **Worksheet** | [Worksheet_03_ReLU_Leaky_ReLU_ELU_and_Softmax.pdf](02_Worksheets/Worksheet_03_ReLU_Leaky_ReLU_ELU_and_Softmax.pdf) | Worksheet 03: Modern activations and Dying ReLU problem |
| **Worksheet (Extended)** | [Worksheet_03_ReLU_Leaky_ReLU_ELU_Softmax_and_Losses_Extended.pdf](02_Worksheets/Worksheet_03_ReLU_Leaky_ReLU_ELU_Softmax_and_Losses_Extended.pdf) | Extended Worksheet 03 (29 pages): ReLU, Leaky ReLU, ELU, Softmax & Loss summaries |
| **Visualization** | [Module_02_Activation_Functions_Explorer.html](03_HTML_Visualizations/Module_02_Activation_Functions_Explorer.html) | Interactive grapher and derivative plotter for activations |
| **Visualization** | [Module_02_Perceptron_and_Network_Activations_Playground.html](03_HTML_Visualizations/Module_02_Perceptron_and_Network_Activations_Playground.html) | Interactive sandbox: decision boundary, loss bowl, presets |
| **Lab Notebook** | [Lab_02_Part_1_Activation_Functions_Live_Demo.ipynb](04_Notebooks/Lab_02_Activation_Functions/Lab_02_Part_1_Activation_Functions_Live_Demo.ipynb) | Live coding: 1-3-1 toy network comparing activation effects |
| **Lab Notebook** | [Lab_02_Part_2_Activation_Functions_PyTorch_1hr_Lab.ipynb](04_Notebooks/Lab_02_Activation_Functions/Lab_02_Part_2_Activation_Functions_PyTorch_1hr_Lab.ipynb) | 1-hour structured lab on activation functions (Student) |
| **Lab Notebook (Solved)** | [Lab_02_Part_2_Activation_Functions_PyTorch_1hr_Lab_Solved.ipynb](04_Notebooks/Lab_02_Activation_Functions/Solved/Lab_02_Part_2_Activation_Functions_PyTorch_1hr_Lab_Solved.ipynb) | 1-hour lab with instructor solutions and exit ticket key |
| **Lab Notebook** | [Lab_02_Part_3_NN_Forward_Prop_and_Loss_Breast_Cancer.ipynb](04_Notebooks/Lab_02_Activation_Functions/Lab_02_Part_3_NN_Forward_Prop_and_Loss_Breast_Cancer.ipynb) | Forward pass and binary cross-entropy on Breast Cancer dataset |

---

### Module 3: Forward Propagation, Loss Functions & Autograd
*Building networks from scratch in PyTorch, implementing loss functions (MSE, MAE, BCE, CCE), and computing gradients via computational graphs.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_03_Loss_Functions.pptx](01_Notes/Lecture_03_Loss_Functions.pptx) | Lecture 3 slides: Regression & classification loss functions |
| **Lab Notebook** | [Lab_03_Part_1_Activation_Functions_Simple_Demo.ipynb](04_Notebooks/Lab_03_ReLU_ELU_Softmax_and_Autograd/Lab_03_Part_1_Activation_Functions_Simple_Demo.ipynb) | Student version: step-by-step activation intuition |
| **Lab Notebook** | [Lab_03_Part_2_NN_Forward_Prop_and_Loss_Bank_Churn.ipynb](04_Notebooks/Lab_03_ReLU_ELU_Softmax_and_Autograd/Lab_03_Part_2_NN_Forward_Prop_and_Loss_Bank_Churn.ipynb) | Forward prop and loss evaluation on Bank Customer Churn data (Student) |
| **Lab Notebook (Solved)** | [Lab_03_Part_2_NN_Forward_Prop_and_Loss_Bank_Churn_Solved.ipynb](04_Notebooks/Lab_03_ReLU_ELU_Softmax_and_Autograd/Solved/Lab_03_Part_2_NN_Forward_Prop_and_Loss_Bank_Churn_Solved.ipynb) | Forward prop and loss evaluation on Bank Customer Churn data (Solved Key) |
| **Lab Notebook** | [Lab_03_Part_3_PyTorch_Autograd_From_First_Principles.ipynb](04_Notebooks/Lab_03_ReLU_ELU_Softmax_and_Autograd/Lab_03_Part_3_PyTorch_Autograd_From_First_Principles.ipynb) | Reverse-mode automatic differentiation from first principles |
| **Lab Notebook** | [Lab_03_Part_4_ReLU_ELU_Softmax_and_Dying_Neuron.ipynb](04_Notebooks/Lab_03_ReLU_ELU_Softmax_and_Autograd/Lab_03_Part_4_ReLU_ELU_Softmax_and_Dying_Neuron.ipynb) | Lab 3: ReLU, Leaky ReLU, ELU, Dying ReLU detection, and Softmax |
| **Lab Notebook** | [Lab_04_Part_1_Loss_Functions_MSE_MAE_BCE_CCE.ipynb](04_Notebooks/Lab_04_Loss_Functions/Lab_04_Part_1_Loss_Functions_MSE_MAE_BCE_CCE.ipynb) | Comprehensive 80-minute lab on standard loss functions |
| **Lab Notebook** | [Lab_04_Part_2_Loss_Functions_Practice_and_Landscapes.ipynb](04_Notebooks/Lab_04_Loss_Functions/Lab_04_Part_2_Loss_Functions_Practice_and_Landscapes.ipynb) | Lab 4: Loss landscapes, California Housing (MSE/MAE), BCE with logits, and CCE |
| **Lab Notebook (Exercise)** | [Lab_04_Exercise_AI_Town_Loss_Functions.ipynb](04_Notebooks/Lab_04_Loss_Functions/Lab_04_Exercise_AI_Town_Loss_Functions.ipynb) | Practice Exercise: Back to AI Town — Teaching Models to Learn (Student) |
| **Lab Notebook (Solved)** | [Lab_04_Exercise_Solution_AI_Town_Loss_Functions.ipynb](04_Notebooks/Lab_04_Loss_Functions/Solved/Lab_04_Exercise_Solution_AI_Town_Loss_Functions.ipynb) | Practice Exercise: Back to AI Town — Teaching Models to Learn (Solution Key) |
| **Guide** | [L1_and_L2_Loss_Deep_Dive_Guide.md](docs/L1_and_L2_Loss_Deep_Dive_Guide.md) | Comprehensive master guide: L1 (MAE) vs. L2 (MSE), gradients, MLE derivation, outlier dynamics, and Huber Loss |

---

### Module 4: Multilayer Perceptrons & Backpropagation
*Chain rule through composite functions, backpropagation error propagation from output layer to hidden units, and parameter counting.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_04_MLP_XOR_and_Backpropagation.pptx](01_Notes/Lecture_04_MLP_XOR_and_Backpropagation.pptx) | Lecture 4 slides: XOR, MLPs, and backpropagation derivations |
| **Notes (Activity)** | [Lecture_04_1-1-1_Neural_Network_Classroom_Projection.docx](01_Notes/Lecture_04_1-1-1_Neural_Network_Classroom_Projection.docx) | Classroom projection worksheet for 1-1-1 neural network |
| **Notes (Activity)** | [Lecture_04_2-2-1_Neural_Network_Student_Activity.docx](01_Notes/Lecture_04_2-2-1_Neural_Network_Student_Activity.docx) | Student activity sheet for 2-2-1 neural network |
| **Worksheet** | [Worksheet_04_MLP_XOR_to_Backpropagation.pdf](02_Worksheets/Worksheet_04_MLP_XOR_to_Backpropagation.pdf) | Worksheet 04: Hand derivations of gradients and parameter counts |
| **Worksheet / Web** | [Worksheet_04_Backpropagation_Output_Layer_Interactive.html](02_Worksheets/Worksheet_04_Backpropagation_Output_Layer_Interactive.html) | Interactive output layer backprop step-by-step calculator |
| **Lab Notebook (Boilerplate)** | [Lab_08_Face_Recognition_MLP_Boilerplate.ipynb](04_Notebooks/Lab_08_Face_Recognition_MLP_Pipeline/Lab_08_Face_Recognition_MLP_Boilerplate.ipynb) | Lab 8: End-to-End MLP Pipeline on Olivetti Faces (Student Boilerplate) |
| **Lab Notebook (Solved)** | [Lab_08_Face_Recognition_MLP_Solved.ipynb](04_Notebooks/Lab_08_Face_Recognition_MLP_Pipeline/Solved/Lab_08_Face_Recognition_MLP_Solved.ipynb) | Lab 8: End-to-End MLP Pipeline on Olivetti Faces (Complete Solved Key) |

---

### Module 5: Gradient Descent & Deep Learning Training Pipeline
*Comparing Batch GD, Stochastic GD (SGD), and Mini-Batch GD, learning rate schedules, and complete modular PyTorch training loops.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_05_GD_Variants_and_Learning_Rate_Strategies.pptx](01_Notes/Lecture_05_GD_Variants_and_Learning_Rate_Strategies.pptx) | Lecture 5 slides: GD variants and learning rate strategies |
| **Worksheet** | [Worksheet_05_Gradient_Descent_and_Optimization.pdf](02_Worksheets/Worksheet_05_Gradient_Descent_and_Optimization.pdf) | Worksheet 05: Hand calculations for GD step updates (PDF) |
| **Visualization** | [Module_05_Gradient_Descent_Types_Interactive_Lab.html](03_HTML_Visualizations/Module_05_Gradient_Descent_Types_Interactive_Lab.html) | Interactive 2D loss surface and optimization path visualizer |
| **Visualization** | [Module_05_Epoch_Circuit_Visual_Analogy.html](03_HTML_Visualizations/Module_05_Epoch_Circuit_Visual_Analogy.html) | Visual race track comparing Batch, Mini-batch, and SGD speeds |
| **Visualization** | [Module_06_Dataset_and_DataLoader_Interactive_Lab.html](03_HTML_Visualizations/Module_06_Dataset_and_DataLoader_Interactive_Lab.html) | Interactive simulation of dataset slicing, batching, and worker processes |
| **Lab Notebook** | [Lab_05_Part_1_PyTorch_Autograd_Computational_Graph.ipynb](04_Notebooks/Lab_05_nn_Module_and_Pipelines/Lab_05_Part_1_PyTorch_Autograd_Computational_Graph.ipynb) | PyTorch Autograd computational graph inspection |
| **Lab Notebook** | [Lab_05_Part_1_Quiz_Autograd_in_AI_Town.ipynb](04_Notebooks/Lab_05_nn_Module_and_Pipelines/Lab_05_Part_1_Quiz_Autograd_in_AI_Town.ipynb) | Practical Autograd quiz and problem scenarios |
| **Lab Notebook (Practice)** | [Lab_05_Part_2_Practice_Breast_Cancer_nn_Module.ipynb](04_Notebooks/Lab_05_nn_Module_and_Pipelines/Lab_05_Part_2_Practice_Breast_Cancer_nn_Module.ipynb) | Practice Exercise: Breast Cancer classification with 10 student TODOs |
| **Lab Notebook (Solved)** | [Lab_05_Part_2_nn_Module_Breast_Cancer_Pipeline.ipynb](04_Notebooks/Lab_05_nn_Module_and_Pipelines/Solved/Lab_05_Part_2_nn_Module_Breast_Cancer_Pipeline_Solved.ipynb) | Lab 5: Building a binary classifier with PyTorch `nn.Module` on Breast Cancer data |
| **Lab Notebook** | [Lab_05_Part_3_In_Class_Diabetes_Prediction_Boilerplate.ipynb](04_Notebooks/Lab_05_nn_Module_and_Pipelines/Lab_05_Part_3_In_Class_Diabetes_Prediction_Boilerplate.ipynb) | In-class exercise boilerplate on Pima Indians Diabetes dataset |
| **Lab Notebook (Solved)** | [Lab_05_Part_3_In_Class_Diabetes_Prediction_Solved.ipynb](04_Notebooks/Lab_05_nn_Module_and_Pipelines/Solved/Lab_05_Part_3_In_Class_Diabetes_Prediction_Solved.ipynb) | In-class exercise solved key with executed loss curves |
| **Diagram** | [network_diagram.png](04_Notebooks/Lab_05_nn_Module_and_Pipelines/network_diagram.png) | Architecture diagram for Lab 5 neural network |
| **Lab Notebook** | [Lab_06_Part_1_Gradient_Descent_Batch_vs_SGD.ipynb](04_Notebooks/Lab_06_Gradient_Descent_and_DataLoaders/Lab_06_Part_1_Gradient_Descent_Batch_vs_SGD.ipynb) | Lab 6 Part 1: Empirical comparison of Batch vs SGD with execution plots |
| **Lab Notebook** | [Lab_06_Part_2_PyTorch_Dataset_DataLoader_Pipeline.ipynb](04_Notebooks/Lab_06_Gradient_Descent_and_DataLoaders/Lab_06_Part_2_PyTorch_Dataset_DataLoader_Pipeline.ipynb) | Lab 6 Part 2: Deep dive into PyTorch `Dataset` and `DataLoader` machinery |
| **Lab Notebook** | [Lab_06_Part_3_PyTorch_Training_Pipeline.ipynb](04_Notebooks/Lab_06_Gradient_Descent_and_DataLoaders/Lab_06_Part_3_PyTorch_Training_Pipeline.ipynb) | Lab 6 Part 3: End-to-end training pipeline with dataset loaders & evaluation |
| **Lab Notebook (Practice)** | [Lab_06_Part_4_Exercise_Fashion_MNIST_Pipeline.ipynb](04_Notebooks/Lab_06_Gradient_Descent_and_DataLoaders/Lab_06_Part_4_Exercise_Fashion_MNIST_Pipeline.ipynb) | Practice Exercise: Fashion-MNIST 70k images end-to-end pipeline with 10 TODOs |
| **Lab Notebook (Classroom)** | [Lecture_06_Gradient_Descent_Classroom_Colab.ipynb](04_Notebooks/Lab_06_Gradient_Descent_and_DataLoaders/Lecture_06_Gradient_Descent_Classroom_Colab.ipynb) | Classroom Colab notebook on Gradient Descent variants |

---

### Module 6: Optimizers with Memory (Momentum, NAG, RMSProp, Adam)
*Why raw SGD gets stuck in ravines, exponentially weighted moving averages (EWMA), Momentum, Nesterov Accelerated Gradient (NAG), and the Optimizer Zoo.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_06_Advanced_Optimizers_EWMA_to_AdamW.pptx](01_Notes/Lecture_06_Advanced_Optimizers_EWMA_to_AdamW.pptx) | Lecture 6 slides: Advanced optimizers evolution (EWMA → AdamW) |
| **Worksheet** | [Worksheet_06_Optimizers_With_Memory_Student.pdf](02_Worksheets/Worksheet_06_Optimizers_With_Memory_Student.pdf) | Worksheet 06: Student practice worksheet (unsolved) |
| **Worksheet (Solved)** | [Worksheet_06_Optimizers_With_Memory_Solved.pdf](02_Worksheets/Solved%20and%20Markdowns/Worksheet_06_Optimizers_With_Memory_Solved.pdf) | Worksheet 06: Full step-by-step solved key derivations |
| **Worksheet / Web** | [Worksheet_07_Momentum_EWMA_and_NAG_Interactive.html](02_Worksheets/Worksheet_07_Momentum_EWMA_and_NAG_Interactive.html) | Interactive Worksheet 07: SGD &rarr; EWMA &rarr; Momentum &rarr; NAG |
| **Worksheet / Web** | [Worksheet_08_Adaptive_Learning_AdaGrad_RMSProp_and_Adam_Interactive.html](02_Worksheets/Worksheet_08_Adaptive_Learning_AdaGrad_RMSProp_and_Adam_Interactive.html) | Interactive Worksheet 08: Adaptive Learning Rates &middot; AdaGrad &rarr; RMSProp &rarr; Adam |
| **Visualization** | [Module_06_Gradient_Descent_Interactive_Lecture.html](03_HTML_Visualizations/Module_06_Gradient_Descent_Interactive_Lecture.html) | Explorable gradient descent trajectory visualizer |
| **Visualization** | [Module_05_Worksheet_07_Momentum_EWMA_and_NAG_Interactive.html](03_HTML_Visualizations/Module_05_Worksheet_07_Momentum_EWMA_and_NAG_Interactive.html) | Interactive momentum and NAG comparison tool (mirror of Worksheet 07) |
| **Visualization** | [Module_05_Worksheet_08_Adaptive_Learning_AdaGrad_RMSProp_Adam_Interactive.html](03_HTML_Visualizations/Module_05_Worksheet_08_Adaptive_Learning_AdaGrad_RMSProp_Adam_Interactive.html) | Interactive adaptive learning rates comparison tool — AdaGrad, RMSProp, Adam (mirror of Worksheet 08) |
| **Lab Notebook** | [Lab_07_Part_A_Optimizers_Zoo_Ravine_Trajectories.ipynb](04_Notebooks/Lab_07_The_Optimizer_Zoo/Lab_07_Part_A_Optimizers_Zoo_Ravine_Trajectories.ipynb) | Lab 7 Part A: 2D quadratic ravine loss optimizer trajectories |
| **Lab Notebook** | [Lab_07_The_Optimizer_Zoo_SGD_to_Adam.ipynb](04_Notebooks/Lab_07_The_Optimizer_Zoo/Lab_07_The_Optimizer_Zoo_SGD_to_Adam.ipynb) | Lab 7: The complete Optimizer Zoo navigating SGD, Momentum, NAG, AdaGrad, RMSProp, and Adam |
| **Lab Notebook (Classroom)** | [Lecture_06_Optimizers_Classroom_Colab.ipynb](04_Notebooks/Lab_07_The_Optimizer_Zoo/Lecture_06_Optimizers_Classroom_Colab.ipynb) | Classroom Colab notebook on Momentum, AdaGrad, RMSProp & Adam |

---

### Module 7: Overfitting, Underfitting & Regularization
*Analyzing model capacity, bias-variance tradeoff, decision boundaries on overlapping classes, and repairing high-variance networks using L2 weight decay, L1 sparsity, BatchNorm, and Dropout.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_07_Bias_Variance_Tradeoff.pptx](01_Notes/Lecture_07_Bias_Variance_Tradeoff.pptx) | Lecture 7 slides: Model capacity, bias-variance tradeoff & generalization |
| **Notes (Slides)** | [Lecture_08_Regularization.pptx](01_Notes/Lecture_08_Regularization.pptx) | Lecture 8 slides: L1/L2 weight decay, Dropout, BatchNorm & Early Stopping |
| **Worksheet / Web** | [Worksheet_09_Regularisation_Interactive.html](02_Worksheets/Worksheet_09_Regularisation_Interactive.html) | Interactive Worksheet 09: Overfitting, L2, L1, Early Stopping, Dropout, and live in-browser training lab |
| **Visualization** | [Module_07_Generalisation_and_Model_Capacity_Interactive_Lab.html](03_HTML_Visualizations/Module_07_Generalisation_and_Model_Capacity_Interactive_Lab.html) | Interactive model capacity dial, training timeline, resampling & double descent explorer (Bias–Variance Tradeoff & Double Descent) |
| **Visualization** | [Module_07_Overfitting_Playground.html](03_HTML_Visualizations/Module_07_Overfitting_Playground.html) | Standalone interactive playground for model capacity, noise, and polynomial degree fitting |
| **Visualization** | [Module_07_Regularizing_MyNN_Interactive_Comparison.html](03_HTML_Visualizations/Module_07_Regularizing_MyNN_Interactive_Comparison.html) | Interactive dashboard comparing Baseline vs L2 vs Dropout+BatchNorm in `MyNN` |
| **Visualization** | [Module_07_Regularisation_Decision_Boundary_Interactive.html](03_HTML_Visualizations/Module_07_Regularisation_Decision_Boundary_Interactive.html) | Interactive Regularization Lab: decision boundary visualization (L2, L1, Dropout) |
| **Visualization** | [Module_07_Worksheet_09_Regularisation_Interactive.html](03_HTML_Visualizations/Module_07_Worksheet_09_Regularisation_Interactive.html) | Mirror copy of Worksheet 09 Regularisation in visualizations folder |
| **Presentation / Web** | [Regularisation Lecture Sheet (Local)](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/regularisation/index.html) | Ashwin Tewary: L2, L1, Dropout, BatchNorm, and Early Stopping interactive lecture presentation |
| **Practice Sheet** | [Generalisation Practice (Local)](03_HTML_Visualizations/Ashwin_Tewary_Presentations/practice/generalisation/index.html) | Ashwin Tewary: Bias–Variance Tradeoff, Double Descent — click-to-fill numerical exercises |
| **Practice Sheet** | [Regularisation Practice (Local)](03_HTML_Visualizations/Ashwin_Tewary_Presentations/practice/regularisation/index.html) | Ashwin Tewary: L2, L1, Dropout, BatchNorm — worked numerical examples with textbook references |
| **Practice Sheet (Web)** | [Generalisation Practice (Web)](https://ashwin-tewary.github.io/dl-worksheets/practice/generalisation/) | Ashwin Tewary online: Bias–Variance Tradeoff & Double Descent |
| **Practice Sheet (Web)** | [Regularisation Practice (Web)](https://ashwin-tewary.github.io/dl-worksheets/practice/regularisation/) | Ashwin Tewary online: L2, L1, Dropout, BatchNorm numerical practice |
| **Lab Notebook** | [Lab_09_Overfitting_Underfitting_and_Regularization.ipynb](04_Notebooks/Lab_09_Overfitting_Underfitting_and_Regularization/Lab_09_Overfitting_Underfitting_and_Regularization.ipynb) | Lab 9: Underfitting, Overfitting, and Regularisation on Moons dataset (Student) |
| **Lab Notebook (Solved)** | [Lab_09_Overfitting_Underfitting_and_Regularization_Solved.ipynb](04_Notebooks/Lab_09_Overfitting_Underfitting_and_Regularization/Solved/Lab_09_Overfitting_Underfitting_and_Regularization_Solved.ipynb) | Lab 9: Complete reference key with Model 1, Model 2, Model 3, L2, L1, and Dropout |
| **Lab Notebook (Live)** | [Lab_09_Live_Fighting_Overfitting_MyNN.ipynb](04_Notebooks/Lab_09_Overfitting_Underfitting_and_Regularization/Lab_09_Live_Fighting_Overfitting_MyNN.ipynb) | Classroom live notebook: Baseline vs L2 vs Dropout+BatchNorm on `MyNN` |
| **Lab Notebook (Classroom)** | [Lecture_08_Overfitting_Underfitting_Classroom_Colab.ipynb](04_Notebooks/Lab_09_Overfitting_Underfitting_and_Regularization/Lecture_08_Overfitting_Underfitting_Classroom_Colab.ipynb) | Classroom Colab notebook on underfitting, overfitting & regularization |
| **Exercises** | [Model_Optimizations_Regularization_Techniques_Exercises.ipynb](04_Notebooks/Lab_09_Overfitting_Underfitting_and_Regularization/Exercises/Model_Optimizations_Regularization_Techniques_Exercises.ipynb) | Practice exercises for Dropout, L1/L2 regularization, and Early Stopping on churn data |
| **Exercises (Solved)** | [Model_Optimizations_Regularization_Techniques_Solutions.ipynb](04_Notebooks/Lab_09_Overfitting_Underfitting_and_Regularization/Exercises/Model_Optimizations_Regularization_Techniques_Solutions.ipynb) | Complete solution key for Regularization Techniques exercises |
| **Lab Notebook** | [ANN_Regularization_BatchNorm_Dropout_L2.ipynb](04_Notebooks/Lab_09_Overfitting_Underfitting_and_Regularization/Exercises/ANN_Regularization_BatchNorm_Dropout_L2.ipynb) | Fighting Overfitting: Adding BatchNorm1d, Dropout & weight decay (L2) to `MyNN` |

---

### Contest 1 Preparation: Comprehensive Practice Quiz
*50 interactive practice questions provided by the instructor testing all core deep learning concepts leading into Contest 1, featuring timer, progress dots, score tracking, difficulty tiers, and instant explanations.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Interactive Quiz** | [Deep_Learning_Contest_1_Practice_Quiz.html](03_HTML_Visualizations/Deep_Learning_Contest_1_Practice_Quiz.html) | Contest 1 Practice Quiz: 50 questions across 15 DL topics with instant justifications |

---

### In-Class Kaggle Competition 1 (14 Sep 2026): Flagged or Fraud?
*Classification challenge predicting flagged/fraudulent transactions using deep tabular ResNet, multi-layer perceptrons, preprocessing pipelines, and systematic regularization strategies.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Competition Notebook** | [Kaggle_Competition_01_Flagged_or_Fraud.ipynb](04_Notebooks/Kaggle_Competition_01_Flagged_or_Fraud_14_Sep_2026/Kaggle_Competition_01_Flagged_or_Fraud.ipynb) | End-to-end unified ~90%+ solution with complete Technique Cards implementation, Tabular ResNet, 5-Fold CV, and hybrid ensembling |
| **Training Dataset** | [Train Data.csv](04_Notebooks/Kaggle_Competition_01_Flagged_or_Fraud_14_Sep_2026/Train%20Data.csv) | 20,000 labeled transaction records with 20 tabular features |
| **Testing Dataset** | [Test Data.csv](04_Notebooks/Kaggle_Competition_01_Flagged_or_Fraud_14_Sep_2026/Test%20Data.csv) | 30,000 unlabeled transaction records for evaluation |
| **Technique Cards** | [Contest_02_Flagged_or_Fraud_Technique_Cards.html](04_Notebooks/Kaggle_Competition_01_Flagged_or_Fraud_14_Sep_2026/Contest_02_Flagged_or_Fraud_Technique_Cards.html) | Interactive technique cards: what to try, where it goes, and how to verify |
| **Technique Cards (Code)** | [Contest_02_Flagged_or_Fraud_Technique_Cards_Code.html](04_Notebooks/Kaggle_Competition_01_Flagged_or_Fraud_14_Sep_2026/Contest_02_Flagged_or_Fraud_Technique_Cards_Code.html) | Interactive technique cards with expandable code snippets and implementation hints |
| **Instructor Cards Code** | [instructor_card_code.ipynb](04_Notebooks/Kaggle_Competition_01_Flagged_or_Fraud_14_Sep_2026/Materials/instructor_card_code.ipynb) | Teacher's reference notebook with working PyTorch code for all 25 technique cards |
| **Instructor Solution** | [instructor_solution_notebook.ipynb](04_Notebooks/Kaggle_Competition_01_Flagged_or_Fraud_14_Sep_2026/Materials/instructor_solution_notebook.ipynb) | Official instructor baseline benchmark and solution pipeline |
| **Starter Notebook** | [starter_notebook.ipynb](04_Notebooks/Kaggle_Competition_01_Flagged_or_Fraud_14_Sep_2026/Materials/starter_notebook.ipynb) | Official clean competition starter notebook |

---

### Module 8: Hardware Acceleration, Scaling & Overfitting on Fashion-MNIST
*Benchmarking CPU vs GPU training speed with PyTorch DataLoader, scaling up to the full 60,000 Fashion-MNIST dataset, and diagnosing real-world high-capacity overfitting.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Lab Notebook (Part 1)** | [Lab_10_Part_1_Fashion_MNIST_CPU_vs_GPU_Speed.ipynb](04_Notebooks/Lab_10_ANN_Fashion_MNIST_CPU_vs_GPU_and_Scaling/Lab_10_Part_1_Fashion_MNIST_CPU_vs_GPU_Speed.ipynb) | Lab 10 Part 1: CPU vs GPU training speed benchmark on Fashion-MNIST subset (Student) |
| **Lab Notebook (Part 1 Solved)** | [Lab_10_Part_1_Fashion_MNIST_CPU_vs_GPU_Speed_Solved.ipynb](04_Notebooks/Lab_10_ANN_Fashion_MNIST_CPU_vs_GPU_and_Scaling/Solved/Lab_10_Part_1_Fashion_MNIST_CPU_vs_GPU_Speed_Solved.ipynb) | Lab 10 Part 1: Solved reference with CPU vs GPU timing benchmark outputs & bar plots |
| **Lab Notebook (Part 2)** | [Lab_10_Part_2_Fashion_MNIST_GPU_Full_Dataset_Scaling.ipynb](04_Notebooks/Lab_10_ANN_Fashion_MNIST_CPU_vs_GPU_and_Scaling/Lab_10_Part_2_Fashion_MNIST_GPU_Full_Dataset_Scaling.ipynb) | Lab 10 Part 2: GPU training on full 60k dataset across 10 epochs & overfitting check (Student) |
| **Lab Notebook (Part 2 Solved)** | [Lab_10_Part_2_Fashion_MNIST_GPU_Full_Dataset_Scaling_Solved.ipynb](04_Notebooks/Lab_10_ANN_Fashion_MNIST_CPU_vs_GPU_and_Scaling/Solved/Lab_10_Part_2_Fashion_MNIST_GPU_Full_Dataset_Scaling_Solved.ipynb) | Lab 10 Part 2: Solved key with 98.2% train vs 88.9% test accuracy diagnosis |

---

### Module 9: Automated Hyperparameter Tuning with Optuna
*Bayesian optimization using Tree-structured Parzen Estimator (TPE), defining dynamic trial search spaces for hidden layers, units, learning rates, weight decays, and pruning unpromising runs across real-world datasets.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Visualization** | [Module_09_Optuna_Architecture.html](03_HTML_Visualizations/Module_09_Optuna_Architecture.html) | Interactive architecture walkthrough of an Optuna study, sampler & pruner |
| **Visualization** | [Module_09_Optuna_vs_GridSearch_vs_RandomSearch.html](03_HTML_Visualizations/Module_09_Optuna_vs_GridSearch_vs_RandomSearch.html) | Visual comparison: Grid Search vs Random Search vs Optuna TPE |
| **Lab Notebook** | [Lab_11_Optuna_Hyperparameter_Tuning_Fashion_MNIST.ipynb](04_Notebooks/Lab_11_Hyperparameter_Tuning_with_Optuna/Lab_11_Optuna_Hyperparameter_Tuning_Fashion_MNIST.ipynb) | Lab 11: End-to-end Optuna study optimizing Fashion-MNIST ANN hyperparameters |
| **Lab Notebook (Boilerplate)** | [Lab_11_Olivetti_Faces_Optuna_Boilerplate.ipynb](04_Notebooks/Lab_11_Hyperparameter_Tuning_with_Optuna/Lab_11_Olivetti_Faces_Optuna_Boilerplate.ipynb) | Lab 11: Hyperparameter tuning boilerplate on Olivetti Faces dataset with student TODOs |
| **Lab Notebook (Solved)** | [Lab_11_Olivetti_Faces_Optuna_Solved.ipynb](04_Notebooks/Lab_11_Hyperparameter_Tuning_with_Optuna/Solved/Lab_11_Olivetti_Faces_Optuna_Solved.ipynb) | Lab 11: Complete Optuna solution key on Olivetti Faces dataset |
| **Lab Notebook (Boilerplate)** | [Lab_11_QuickDraw_Optuna_Boilerplate.ipynb](04_Notebooks/Lab_11_Hyperparameter_Tuning_with_Optuna/Lab_11_QuickDraw_Optuna_Boilerplate.ipynb) | Lab 11: Hyperparameter tuning boilerplate on Google Quick, Draw! doodle dataset |
| **Lab Notebook (Solved)** | [Lab_11_QuickDraw_Optuna_Solved.ipynb](04_Notebooks/Lab_11_Hyperparameter_Tuning_with_Optuna/Solved/Lab_11_QuickDraw_Optuna_Solved.ipynb) | Lab 11: Complete Optuna solution key on Google Quick, Draw! dataset |

---

### Module 10: Weight Initialization & Symmetry Breaking
*Investigating the mathematical and empirical impact of initial weight distributions on deep networks: Zero initialization failure & symmetry lock, Random Normal vanishing/exploding variance, Xavier/Glorot for symmetric activations, and He/Kaiming for ReLU.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Lab Notebook** | [Lab_12_Weight_Initialization_Guided.ipynb](04_Notebooks/Lab_12_Weight_Initialization/Lab_12_Weight_Initialization_Guided.ipynb) | Lab 12: Comprehensive guided notebook analyzing Zero, Random, Xavier, and He initialization |
| **Lab Notebook (Classroom)** | [Lecture_09_Weight_Initialization_Classroom_Colab.ipynb](04_Notebooks/Lab_12_Weight_Initialization/Lecture_09_Weight_Initialization_Classroom_Colab.ipynb) | Classroom Colab notebook on Weight Initialization & variance scaling |
| **Worksheet Notebook** | [Worksheet_10_Weight_Initialization_Guided.ipynb](02_Worksheets/Worksheet_10_Weight_Initialization_Guided.ipynb) | Worksheet 10: Interactive notebook covering weight distributions, variance scaling & gradient flow |
| **Presentation (Local)** | [Initialization Lecture Sheet (Local)](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/initialization/index.html) | Ashwin Tewary: Interactive Weight Initialization lecture presentation |

---

### Module 11: Convolutional Neural Networks (CNNs) & Receptive Fields
*Moving beyond flat MLPs into computer vision: spatial locality, translation equivariance, discrete 2D convolutions, stride, padding, pooling, receptive field growth dynamics, and PyTorch shape tracing.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_10_Convolutional_Neural_Networks.pptx](01_Notes/Lecture_10_Convolutional_Neural_Networks.pptx) | Lecture 10 slides: Convolutional Neural Networks fundamentals |
| **Notes (Study Doc)** | [Lecture_10_CNN_Study_Notes.docx](01_Notes/Lecture_10_CNN_Study_Notes.docx) | Comprehensive CNN study notes document |
| **Lab Notebook** | [Lab_13_CNN_Fashion_MNIST.ipynb](04_Notebooks/Lab_13_CNN_Fashion_MNIST/Lab_13_CNN_Fashion_MNIST.ipynb) | Lab 13: End-to-end PyTorch CNN pipeline on Fashion-MNIST with shape tracing & visualization |
| **Lab Notebook (CIFAR-10)** | [Lab_14_CNN_Hyperparameter_Tuning_CIFAR10_Project.ipynb](04_Notebooks/Lab_14_CNN_CIFAR10_and_Optuna/Lab_14_CNN_Hyperparameter_Tuning_CIFAR10_Project.ipynb) | CIFAR-10 CNN project with Optuna hyperparameter tuning |
| **Lab Notebook (Sparsh)** | [Sparsh_CNN_CIFAR10_Classification.ipynb](04_Notebooks/Lab_14_CNN_CIFAR10_and_Optuna/Sparsh_CNN_CIFAR10_Classification.ipynb) | Sparsh Bansal Lab 12: CNN classification on CIFAR-10 with BatchNorm & Dropout |
| **Lab Notebook (KMNIST)** | [Lab_14_KMNIST_CNN_Optuna_Student_Exercise.ipynb](04_Notebooks/Lab_14_CNN_CIFAR10_and_Optuna/Lab_14_KMNIST_CNN_Optuna_Student_Exercise.ipynb) | KMNIST CNN + Optuna student exercise |
| **Lab Notebook (KMNIST Solved)** | [Lab_14_KMNIST_CNN_Optuna_Solution.ipynb](04_Notebooks/Lab_14_CNN_CIFAR10_and_Optuna/Solved/Lab_14_KMNIST_CNN_Optuna_Solution.ipynb) | KMNIST CNN + Optuna complete solution |
| **Lab Notebook (SVHN)** | [Lab_14_SVHN_ResidualCNN_Optuna_Student_Exercise.ipynb](04_Notebooks/Lab_14_CNN_CIFAR10_and_Optuna/Lab_14_SVHN_ResidualCNN_Optuna_Student_Exercise.ipynb) | SVHN Residual CNN + Optuna student exercise |
| **Lab Notebook (SVHN Solved)** | [Lab_14_SVHN_ResidualCNN_Optuna_Solution.ipynb](04_Notebooks/Lab_14_CNN_CIFAR10_and_Optuna/Solved/Lab_14_SVHN_ResidualCNN_Optuna_Solution.ipynb) | SVHN Residual CNN + Optuna complete solution |
| **Interactive Worksheet** | [Worksheet_09_CNN_From_Pixels_to_Patterns_Interactive.html](02_Worksheets/Worksheet_09_CNN_From_Pixels_to_Patterns_Interactive.html) | Interactive Worksheet 09 (CNN): Pixels & RGB, Sobel filters, convolution, ReLU, stride, padding, pooling, and LeNet quizzes |
| **Visualization (Mirror)** | [Module_10_Worksheet_09_CNN_Pixels_to_Patterns_Interactive.html](03_HTML_Visualizations/Module_10_Worksheet_09_CNN_Pixels_to_Patterns_Interactive.html) | Mirror copy of CNN Worksheet 09 in visualizations folder |
| **Visualization (Arun)** | [Module_11_Arun_CNN_Field_Lab_Interactive_Worksheet.html](03_HTML_Visualizations/Module_11_Arun_CNN_Field_Lab_Interactive_Worksheet.html) | Arun Chauhan CNN Field Lab interactive worksheet (offline mirror) |
| **Comprehensive Guide** | [CNN_and_Receptive_Fields_Deep_Dive_Guide.md](docs/CNN_and_Receptive_Fields_Deep_Dive_Guide.md) | Complete guide covering convolution math, output dimensions, receptive field recurrence & self-implementation |
| **Interactive Presentation (Local)** | [CNN Presentation](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/cnn/index.html) | Offline-ready interactive presentation sheet with live filters, feature maps, and receptive field explorer |
| **Interactive Presentation (Web)** | [Ashwin Tewary CNN Lecture Sheet](https://ashwin-tewary.github.io/dl-worksheets/presentations/cnn/#field) | Live lecture sheet by Ashwin Tewary focusing on receptive field growth and VGG kernel design |
| **Self-Implementation Dataset** | [Kaggle ImageNet-10k](https://www.kaggle.com/datasets/priyerana/imagenet-10k) | Reference dataset for testing custom CNN architectures and transfer learning |

---

### Module 12: CNN Architectures (LeNet-5, AlexNet & VGG-16)
*Tracing network depth, parameter counts, real activation maps, feature degradation, and the evolution from classical LeNet to deep VGG stacks.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_11_CNN_Architectures_AlexNet_VGG_and_ResNets.pptx](01_Notes/Lecture_11_CNN_Architectures_AlexNet_VGG_and_ResNets.pptx) | Lecture 11 slides: AlexNet, VGG, and ResNets |
| **Notes (Paper)** | [Lecture_10_LeNet_5_Research_Paper.pdf](01_Notes/Lecture_10_LeNet_5_Research_Paper.pdf) | Original LeCun et al. LeNet-5 research paper |
| **Notes (Study Doc)** | [Lecture_10_LeNet_5_Complete_Study_Notes.docx](01_Notes/Lecture_10_LeNet_5_Complete_Study_Notes.docx) | Complete study notes for LeNet-5 architecture |
| **Notes (Study Doc)** | [Lecture_11_VGG16_Complete_Study_Notes.docx](01_Notes/Lecture_11_VGG16_Complete_Study_Notes.docx) | Complete study notes for VGG-16 architecture |
| **Lab Notebook (Teaching)** | [LeNet_Digit_Recognition_Teaching.ipynb](04_Notebooks/Lab_15_CNN_Architectures/LeNet_Digit_Recognition_Teaching.ipynb) | LeNet-5 digit recognition teaching notebook |
| **Lab Notebook** | [Lab_15_AlexNet_Architecture_From_Scratch.ipynb](04_Notebooks/Lab_15_CNN_Architectures/Lab_15_AlexNet_Architecture_From_Scratch.ipynb) | AlexNet architecture implemented from scratch in PyTorch |
| **Lab Notebook (Teaching)** | [VGG16_Image_Recognition_Teaching.ipynb](04_Notebooks/Lab_15_CNN_Architectures/VGG16_Image_Recognition_Teaching.ipynb) | VGG-16 image recognition teaching notebook |
| **Interactive Worksheet** | [Worksheet_10_Inside_LeNet_AlexNet_VGG16_Interactive.html](02_Worksheets/Worksheet_10_Inside_LeNet_AlexNet_VGG16_Interactive.html) | Inside LeNet, AlexNet & VGG-16: Architecture diagrams, handwritten digit inference, live activation maps, shape & parameter exercises |
| **Visualization (Mirror)** | [Module_11_Worksheet_10_Inside_LeNet_AlexNet_VGG16_Interactive.html](03_HTML_Visualizations/Module_11_Worksheet_10_Inside_LeNet_AlexNet_VGG16_Interactive.html) | Mirror copy of Worksheet 10 (LeNet/AlexNet/VGG16) in visualizations folder |
| **Interactive Presentation (Local)** | [CNN Architectures Presentation](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/cnn-architectures/index.html) | Shattered gradients, residual connections, ResNet, Inception, depthwise separable convolutions, and interactive calculators |
| **Interactive Presentation (Web)** | [Ashwin Tewary CNN Architectures Sheet](https://ashwin-tewary.github.io/dl-worksheets/presentations/cnn-architectures/) | Online presentation sheet with guided animated walkthroughs |

---

### Module 13: Inception & Residual Networks (GoogLeNet & ResNet)
*Overcoming vanishing gradients and degradation: multiscale parallel 1x1 bottleneck reductions in Inception vs identity shortcut residual mappings in ResNet.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_12_Advanced_CNN_Architectures_and_Applications.pptx](01_Notes/Lecture_12_Advanced_CNN_Architectures_and_Applications.pptx) | Lecture 12 slides: Advanced CNN architectures and applications |
| **Lab Notebook (Colab)** | [GoogLeNet_Inception_v1_From_Scratch_Colab.ipynb](04_Notebooks/Lab_15_CNN_Architectures/GoogLeNet_Inception_v1_From_Scratch_Colab.ipynb) | GoogLeNet / Inception v1 implemented from scratch in PyTorch |
| **Lab Notebook (Colab)** | [ResNet_From_Scratch_Colab.ipynb](04_Notebooks/Lab_15_CNN_Architectures/ResNet_From_Scratch_Colab.ipynb) | ResNet residual blocks & architecture implemented from scratch |
| **Lab Notebook** | [Lab_15_CNN_Architectures_AlexNet_VGG_ResNet.ipynb](04_Notebooks/Lab_15_CNN_Architectures/Lab_15_CNN_Architectures_AlexNet_VGG_ResNet.ipynb) | CIFAR-10 benchmark comparing CNN vs AlexNet vs VGG vs ResNet |
| **Lab Notebook (Sparsh)** | [Sparsh_CNN_Architectures_AlexNet_VGG_ResNet.ipynb](04_Notebooks/Lab_15_CNN_Architectures/Sparsh_CNN_Architectures_AlexNet_VGG_ResNet.ipynb) | Sparsh Bansal Lab 13: AlexNet, VGG, ResNet on CIFAR-10 |
| **Interactive Worksheet** | [Worksheet_11_Inception_and_ResNet_Interactive.html](02_Worksheets/Worksheet_11_Inception_and_ResNet_Interactive.html) | Inception & ResNet: Multiscale branches, 1x1 convolutions, residual learning, MCQs, and full GoogLeNet/ResNet-18 diagrams |
| **Interactive Visualization** | [Module_12_Worksheet_11_Inception_and_ResNet_Interactive.html](03_HTML_Visualizations/Module_12_Worksheet_11_Inception_and_ResNet_Interactive.html) | Self-contained visual discovery environment for deep residual networks |

---

### Module 14: Sequence Modelling & Gated RNNs (LSTM, GRU & Bidirectional)
*Sequential dependencies, causal inputs and targets, hidden state recurrence, unrolling, vanishing/exploding gradients through time, and gating mechanisms.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_15_Sequence_Modelling_2_LSTM_GRU.pptx](01_Notes/Lecture_15_Sequence_Modelling_2_LSTM_GRU.pptx) | Lecture 15 slides: Sequence Modelling 2 — LSTM and GRU |
| **Interactive Worksheet** | [Worksheet_12_LSTM_and_GRU_Interactive.html](02_Worksheets/Worksheet_12_LSTM_and_GRU_Interactive.html) | Kartik Gupta Worksheet 12: Interactive LSTM and GRU gates & cell state walkthrough |
| **Visualization (Mirror)** | [Module_14_Worksheet_12_LSTM_and_GRU_Interactive.html](03_HTML_Visualizations/Module_14_Worksheet_12_LSTM_and_GRU_Interactive.html) | Mirror copy of Worksheet 12 (LSTM & GRU) in visualizations folder |
| **Interactive Presentation (Local)** | [Sequence Modelling Presentation](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/sequence-modelling/index.html) | Sequential data, hidden states, RNN unrolling, long-term dependencies, and Stanford architecture diagrams |
| **Interactive Presentation (Local)** | [Gated RNNs Presentation](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/gated-rnns/index.html) | LSTM, GRU & Bidirectional RNNs: gate experiments, gradient-path comparisons, and context design challenges |
| **Lab Notebook** | [Lab_16_RNN_Lab_Student.ipynb](04_Notebooks/Lab_16_RNN_and_Sequence_Modelling/Lab_16_RNN_Lab_Student.ipynb) | Lab 16: PyTorch RNN sequence modelling lab |
| **Lab Notebook (Keras)** | [RNN_Fundamentals_Keras_Colab.ipynb](04_Notebooks/Lab_16_RNN_and_Sequence_Modelling/RNN_Fundamentals_Keras_Colab.ipynb) | Classroom Colab: RNN fundamentals in Keras |
| **Lab Notebook** | [Lab_17_LSTM_Next_Word_Predictor.ipynb](04_Notebooks/Lab_17_LSTM_and_Language_Modelling/Lab_17_LSTM_Next_Word_Predictor.ipynb) | Lab 17: LSTM next-word language modelling predictor |

---

### Module 15: NLP & Text Representations
*Tokenization, preprocessing pipelines, bag-of-words, embeddings, and contextual text representations.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Interactive Presentation (Local)** | [Text Representations Presentation](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/text-representations/index.html) | Ashwin Tewary: Interactive text representations lecture worksheet ([Student Handout](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/text-representations/student-handout.html)) |
| **Lab Notebook** | [Lab_18_NLP_Preprocessing_Class.ipynb](04_Notebooks/Lab_18_NLP_and_Text_Preprocessing/Lab_18_NLP_Preprocessing_Class.ipynb) | Lab 18: NLP text preprocessing pipeline |
| **Lab Notebook (Extended)** | [NLP_Preprocessing_Class_Extended.ipynb](04_Notebooks/Lab_18_NLP_and_Text_Preprocessing/NLP_Preprocessing_Class_Extended.ipynb) | Lecture 16 extended NLP preprocessing notebook |

---

### Module 16: Encoder-Decoder, Attention & Transformers (BERT / GPT)
*Sequence-to-sequence models, attention mechanisms, scaled dot-product self-attention, multi-head attention, positional embeddings, LayerNorm, Encoder/Decoder blocks, and BERT fine-tuning.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_17_Encoder_Decoder_and_Attention_Mechanism.pptx](01_Notes/Lecture_17_Encoder_Decoder_and_Attention_Mechanism.pptx) | Lecture 17 slides: Encoder-Decoder architectures and Attention mechanism |
| **Notes (Slides)** | [Lecture_18_Self_Attention_and_Transformers.pptx](01_Notes/Lecture_18_Self_Attention_and_Transformers.pptx) | Lecture 18 slides: Self-Attention and Transformers |
| **Notes (Slides)** | [Lecture_19_Transformers_2_Scaling_Attention_MHA_and_Positional_Embeddings.pptx](01_Notes/Lecture_19_Transformers_2_Scaling_Attention_MHA_and_Positional_Embeddings.pptx) | Lecture 19 slides: Scaling Attention, Multi-Head Attention & Positional Embeddings |
| **Notes (Slides)** | [Lecture_20_Layer_Norm_and_Encoder_Architecture.pptx](01_Notes/Lecture_20_Layer_Norm_and_Encoder_Architecture.pptx) | Lecture 20 slides: Layer Normalization and Transformer Encoder architecture |
| **Notes (Slides)** | [Lecture_21_Decoder_Architecture_and_Transformers.pptx](01_Notes/Lecture_21_Decoder_Architecture_and_Transformers.pptx) | Lecture 21 slides: Transformer Decoder architecture & autoregressive generation |
| **Interactive Presentation (Local)** | [Encoder-Decoder & Attention Presentation](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/encoder-decoder-attention/index.html) | Ashwin Tewary: Interactive Encoder-Decoder & Attention mechanism lecture worksheet |
| **Interactive Worksheet** | [Worksheet_13_The_Transformer_Interactive.html](02_Worksheets/Worksheet_13_The_Transformer_Interactive.html) | Kartik Gupta Worksheet 13: The Transformer — 9 interactive problems (QKV, Attention, MHA, Positional Encoding, LayerNorm, Causal Masking) |
| **Visualization (Mirror)** | [Module_16_Worksheet_13_The_Transformer_Interactive.html](03_HTML_Visualizations/Module_16_Worksheet_13_The_Transformer_Interactive.html) | Mirror copy of Worksheet 13 (The Transformer) in visualizations folder |
| **Lab Notebook** | [Lab_19_BERT_Spam_Classification.ipynb](04_Notebooks/Lab_19_Transformers_and_BERT/Lab_19_BERT_Spam_Classification.ipynb) | Lab 19: Fine-tuning BERT for spam classification |

---

### Module 17: Transfer Learning, Vision Transformers (ViTs) & Autoencoders
*Reusing pretrained representations (feature extraction vs fine-tuning), patch embeddings in Vision Transformers, and latent representation learning with Autoencoders.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Notes (Slides)** | [Lecture_24_Vision_Transformers.pptx](01_Notes/Lecture_24_Vision_Transformers.pptx) | Lecture 24 slides: Vision Transformers (ViT) |
| **Notes (Slides)** | [Lecture_25_Autoencoders.pptx](01_Notes/Lecture_25_Autoencoders.pptx) | Lecture 25 slides: Autoencoders & latent space representations |
| **Interactive Presentation (Local)** | [Transfer Learning Presentation](03_HTML_Visualizations/Ashwin_Tewary_Presentations/presentations/transfer-learning/index.html) | Pretrained models, feature extraction, layer freezing, augmentation, and CNN limitations motivating ViTs |
| **Lab Notebook** | [Lab_20_ViT_Lab.ipynb](04_Notebooks/Lab_20_Autoencoders_and_ViT/Lab_20_ViT_Lab.ipynb) | Lab 20: Vision Transformer (ViT) classification lab |
| **Lab Notebook** | [Lab_20_Autoencoders.ipynb](04_Notebooks/Lab_20_Autoencoders_and_ViT/Lab_20_Autoencoders.ipynb) | Lab 20: Autoencoders architecture & reconstruction lab |

---

## Past Contest and Midsemester Quizzes

Each quiz has its own PDF containing complete questions, all options, official answers, original diagrams and worked explanations. [Archive index and source notes](05_Exam_Prep/Past_Assessments/README.md).

| Assessment | Date | Questions | Solutions / Papers |
| :--- | :--- | ---: | :--- |
| Contest 1, 2024 batch | 11 September 2026 | 30 | [PDF](05_Exam_Prep/Past_Assessments/Contest_01_2026_Quiz_Solutions.pdf) |
| Midsemester quiz | 14 October 2026 | 30 | [PDF](05_Exam_Prep/Past_Assessments/Mid_Sem_2026_Quiz_Solutions.pdf) |
| Contest 2, 2024 batch (Set A & Set B) | — | 30 | [Set A](05_Exam_Prep/Past_Assessments/Contest_02_2026_Set_A.pdf) · [Set B](05_Exam_Prep/Past_Assessments/Contest_02_2026_Set_B.pdf) · [Worked Solutions PDF](05_Exam_Prep/Past_Assessments/Contest_02_2026_Solutions.pdf) |
| Contest 2, request-created revision | List: 22 November; detail: 27 November 2026 | 1 exposed | [PDF](05_Exam_Prep/Past_Assessments/Contest_02_2026_Revision_Quiz_Solutions.pdf) |

Official keys are preserved. Separately labeled study notes flag source contradictions, including Contest 1 Q27 and midsemester Q27. The Contest 2 revision entry currently exposes only one question.

---

## End-Semester Examination Prep (`05_Exam_Prep/`)

*Course `CSA01C3302` · **100 Marks Total:** **60 Marks System-Based Coding Exam** (4 questions, 1 hr 30 min) + **40 Marks Written Exam** (1 hr 30 min, calculator allowed: 20×1 Objective Section A + 20 Conceptual & Numerical Section B). Higher weightage is placed on post-Mid-Semester lectures.*

| Resource | File | Description |
| :--- | :--- | :--- |
| **Master End-Sem Study Guide** | [00_DL_EndSem_Master_Study_Guide.md](docs/00_DL_EndSem_Master_Study_Guide.md) | Complete Units 1–8 + Deployment study guide, study order, formula sheets, and cross-links |
| **Official Structure & Syllabus** | [endsem.txt](05_Exam_Prep/endsem.txt) · [Exam Structure PDF](05_Exam_Prep/Official_Syllabus/Deep%20Learning%20End-Semester%20Examination%20Structure%20%26%20Syllabus.pdf) · [Blueprint PDF](05_Exam_Prep/Official_Syllabus/Deep_Learning_EndSem_Syllabus%20-%20Structure.pdf) · [Syllabus PDF](05_Exam_Prep/Official_Syllabus/Deep_Learning_EndSem_Syllabus%20-%20Syllabus.pdf) · [Topic Tree PDF](05_Exam_Prep/Official_Syllabus/Deep_Learning_EndSem_Syllabus%20-%20Topic%20Tree.pdf) | Official paper split, 8-unit syllabus, blueprint, and complete topic coverage |
| **System-Based Coding Prep (60M)** | [DL_Practice_Coding_Exam.ipynb](05_Exam_Prep/DL_Practice_Coding_Exam.ipynb) · [Guide](05_Exam_Prep/DL_Practice_Coding_Exam_Guide.md) | 7 PyTorch/NLP exam problems (MLP, Regularization, ResNet/CNN, Bi-LSTM+Attention, Transformer+ViT, VAE+LoRA, BoW/TF-IDF/CBOW) with solutions |
| **Objective Question Bank (20M)** | [DL_Practice_Objective_Bank.pdf](05_Exam_Prep/DL_Practice_Objective_Bank.pdf) ([Markdown](05_Exam_Prep/DL_Practice_Objective_Bank.md)) | 25 MCQs, 4 Match sets (20 pairs), 15 Fill-in-the-blanks, 15 True/False + Answer Key |
| **Subjective & Numerical Bank (20M)** | [DL_Practice_Subjective_and_Numerical_Bank.pdf](05_Exam_Prep/DL_Practice_Subjective_and_Numerical_Bank.pdf) ([Markdown](05_Exam_Prep/DL_Practice_Subjective_and_Numerical_Bank.md)) | 24 conceptual/derivation questions (Q1–Q24) + 18 calculator-ready numericals (N1–N18) + Step-by-step Key |

---

### Data Structures & Algorithms: Teacher's Priority Problem Set
*Foundational problem-solving and technical interview preparation covering core algorithmic patterns: Hashing, Sliding Window, LIFO Stack matching, Interval Sorting, and 2D Grid Graph Traversal.*

| Category | File | Description |
| :--- | :--- | :--- |
| **Comprehensive Guide** | [DSA_Core_Interview_Questions_Guide.md](docs/DSA_Core_Interview_Questions_Guide.md) | Complete guide with conceptual breakdowns, visual walkthroughs, optimal Python solutions & complexity analysis |
| **Problem 1: Two Sum** | [LeetCode #1](https://leetcode.com/problems/two-sum/) | Core array and hash map complement lookup ($O(n)$ time, $O(n)$ space) |
| **Problem 2: Best Time to Buy & Sell Stock** | [LeetCode #121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Fundamental sliding window and running minimum profit tracking ($O(n)$ time, $O(1)$ space) |
| **Problem 3: Valid Parentheses** | [LeetCode #20](https://leetcode.com/problems/valid-parentheses/) | Essential LIFO stack operations and bracket nesting validation ($O(n)$ time, $O(n)$ space) |
| **Problem 4: Merge Intervals** | [LeetCode #56](https://leetcode.com/problems/merge-intervals/) | Staple interval manipulation via start-time sorting & greedy consolidation ($O(n \log n)$ time) |
| **Problem 5: Number of Islands** | [LeetCode #200](https://leetcode.com/problems/number-of-islands/) | Classic 2D matrix graph traversal challenge using DFS/BFS flood-fill ($O(m \times n)$ time) |

---

## How to Use These Materials

1. **Viewing HTML Visualizations & Interactive Labs**:
   Double click any `.html` file inside `03_HTML_Visualizations/` or `02_Worksheets/` to open it in Chrome, Safari, or your default web browser. All visualizers and simulation labs are completely self-contained and run 100% locally with no web server or Python environment needed.
2. **Running Notebooks & Environment Setup**:
   Use the unified launcher (creates `.venv`, installs [requirements.txt](requirements.txt), registers `Python 3 (DL Course)`, and starts JupyterLab):
   ```bash
   ./scripts/launch_jupyter.sh
   ```
   Alternatively, open notebooks directly in Google Colab or run `jupyter lab` manually.
3. **Updating & Running Course Presentations & Worksheets Locally**:
   - **One-Command Master Sync (All 4 GitHub Repositories)**:
     Sync Ashwin Tewary's presentations, Kartik Gupta's interactive worksheets, Sparsh Bansal's interactive labs & CNN notebooks, and Arun Chauhan's CNN Field Lab in a single step:
     ```bash
     ./scripts/update_all_worksheets.sh
     ```
   - **Ashwin Tewary Presentations (Local Server & Browser Launch)**:
     ```bash
     ./scripts/update_ashwin_presentations.sh
     # Direct link to CNN & Receptive Field:
     ./scripts/update_ashwin_presentations.sh --cnn
     # Background detached server:
     ./scripts/update_ashwin_presentations.sh --bg
     ./scripts/update_ashwin_presentations.sh --stop
     ```
   - **Kartik Gupta Interactive Worksheets (Local Server & Browser Launch)**:
     ```bash
     ./scripts/update_kartik_worksheets.sh
     # Direct links to advanced vision & sequence/transformer worksheets:
     ./scripts/update_kartik_worksheets.sh --cnn         # Worksheet 09: CNN
     ./scripts/update_kartik_worksheets.sh --arch        # Worksheet 10: LeNet, AlexNet, VGG-16
     ./scripts/update_kartik_worksheets.sh --resnet      # Worksheet 11: Inception & ResNet
     ./scripts/update_kartik_worksheets.sh --lstm        # Worksheet 12: LSTM & GRU
     ./scripts/update_kartik_worksheets.sh --transformer # Worksheet 13: The Transformer
     # Background detached server:
     ./scripts/update_kartik_worksheets.sh --bg
     ./scripts/update_kartik_worksheets.sh --stop
     ```
4. **Official Course References**:
   - Interactive Presentations Portal: [https://ashwin-tewary.github.io/dl-worksheets/](https://ashwin-tewary.github.io/dl-worksheets/)
   - Interactive Worksheets Portal: [https://kartikgupta98.github.io/dl-worksheets/](https://kartikgupta98.github.io/dl-worksheets/)
   - CNN Field Lab Interactive Worksheet: [https://arunchauhan-coder.github.io/cnn-interactive-worksheet/](https://arunchauhan-coder.github.io/cnn-interactive-worksheet/)
   - Ashwin Tewary DL Repository: [Ashwin Tewary DL Worksheets GitHub](https://github.com/ashwin-tewary/dl-worksheets)
   - Kartik Gupta DL Repository: [Kartik Gupta DL Worksheets GitHub](https://github.com/kartikgupta98/dl-worksheets)
   - Arun Chauhan CNN Field Lab Repository: [Arun Chauhan CNN Worksheet GitHub](https://github.com/arunchauhan-coder/cnn-interactive-worksheet)
   - Slides, Notes & Worksheets: [DL Notes Google Drive](https://drive.google.com/drive/folders/1dFwGfgOvE9a-1veKjbuvSMYV3qb5Swe5)
   - Lab Notebooks: [DL Lab Notebooks Google Drive](https://drive.google.com/drive/folders/1cb0M-aseFx7djB3bF0OrtyB14QLSfaaV)
   - Course Labs Repository: [Newton Deep Learning Labs GitHub](https://github.com/sparshbansal-newton/deep-learning-labs)
