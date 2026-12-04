#!/usr/bin/env bash
# ==============================================================================
# Script: update_all_worksheets.sh
# Purpose: Master updater to sync, strip .git, and organize all instructor
#          materials from both:
#          1. Ashwin Tewary's Presentations (ashwin-tewary/dl-worksheets)
#          2. Kartik Gupta's Interactive Worksheets (kartikgupta98/dl-worksheets)
# ==============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "=================================================================="
echo "    Master Deep Learning Course Materials Updater                 "
echo "=================================================================="
echo ""

echo ">>> [1/4] Updating Ashwin Tewary Lecture Presentations..."
"${SCRIPT_DIR}/update_ashwin_presentations.sh" --update-only
echo ""

echo ">>> [2/4] Updating Kartik Gupta Interactive Worksheets..."
"${SCRIPT_DIR}/update_kartik_worksheets.sh" --update-only
echo ""

echo ">>> [3/4] Syncing Sparsh Bansal Interactive Labs & CNN Notebooks..."
ROOT_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
SPARSH_CACHE="/tmp/sparsh_dl_labs_upstream"
if [ -d "${SPARSH_CACHE}/.git" ]; then
    git -C "${SPARSH_CACHE}" fetch origin main --quiet && git -C "${SPARSH_CACHE}" reset --hard origin/main --quiet
else
    rm -rf "${SPARSH_CACHE}"
    git clone --depth 1 "https://github.com/sparshbansal-newton/deep-learning-labs.git" "${SPARSH_CACHE}" --quiet
fi
[ -f "${SPARSH_CACHE}/gradient-descent-lab.html" ] && cp "${SPARSH_CACHE}/gradient-descent-lab.html" "${ROOT_DIR}/03_HTML_Visualizations/Module_05_Gradient_Descent_Types_Interactive_Lab.html"
[ -f "${SPARSH_CACHE}/dataset-dataloader-lab.html" ] && cp "${SPARSH_CACHE}/dataset-dataloader-lab.html" "${ROOT_DIR}/03_HTML_Visualizations/Module_06_Dataset_and_DataLoader_Interactive_Lab.html"
[ -f "${SPARSH_CACHE}/Notebooks/12_CNN/CNN_CIFAR10_Classification.ipynb" ] && cp "${SPARSH_CACHE}/Notebooks/12_CNN/CNN_CIFAR10_Classification.ipynb" "${ROOT_DIR}/04_Notebooks/Lab_14_CNN_CIFAR10_and_Optuna/Sparsh_CNN_CIFAR10_Classification.ipynb"
[ -f "${SPARSH_CACHE}/Notebooks/13_CNN_Architectures/CNN_Architectures_AlexNet_VGG_ResNet.ipynb" ] && cp "${SPARSH_CACHE}/Notebooks/13_CNN_Architectures/CNN_Architectures_AlexNet_VGG_ResNet.ipynb" "${ROOT_DIR}/04_Notebooks/Lab_15_CNN_Architectures/Sparsh_CNN_Architectures_AlexNet_VGG_ResNet.ipynb"
echo "    [OK] Sparsh Bansal labs synced."
echo ""

echo ">>> [4/4] Syncing Arun Chauhan CNN Field Lab Worksheet..."
ARUN_CACHE="/tmp/arun_cnn_worksheet_upstream"
if [ -d "${ARUN_CACHE}/.git" ]; then
    git -C "${ARUN_CACHE}" fetch origin main --quiet && git -C "${ARUN_CACHE}" reset --hard origin/main --quiet
else
    rm -rf "${ARUN_CACHE}"
    git clone --depth 1 "https://github.com/arunchauhan-coder/cnn-interactive-worksheet.git" "${ARUN_CACHE}" --quiet
fi
[ -f "${ARUN_CACHE}/index.html" ] && cp "${ARUN_CACHE}/index.html" "${ROOT_DIR}/03_HTML_Visualizations/Module_11_Arun_CNN_Field_Lab_Interactive_Worksheet.html"
echo "    [OK] Arun Chauhan CNN worksheet synced."
echo ""

echo "=================================================================="
echo "  All course materials updated successfully!"
echo "  - 02_Worksheets/ has all latest interactive worksheets"
echo "  - 03_HTML_Visualizations/ has Ashwin mirror + standalone labs"
echo "  - 04_Notebooks/ has latest Kaggle materials & CNN notebooks"
echo "  - All .git directories stripped cleanly"
echo "=================================================================="
