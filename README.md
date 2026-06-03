<<<<<<< HEAD
# perceptron
=======
# ML Perceptron Project

## Overview
This repository contains two Python examples related to perceptrons:

- `main.py`: trains a Perceptron classifier using `scikit-learn` on a synthetic binary classification dataset.
- `perceptron.py`: demonstrates a simple AND gate perceptron implementation with hardcoded weights.

## Files
- `main.py`
- `perceptron.py`
- `Remed.md`

## Requirements
- Python 3.8+
- `scikit-learn`

Install dependencies with:

```powershell
pip install scikit-learn
```

## Usage

Run the training example:

```powershell
python .\main.py
```

Run the logical perceptron example:

```powershell
python .\perceptron.py
```

## Notes
- `main.py` uses `sklearn.datasets.make_classification` and `sklearn.linear_model.Perceptron`.
- `perceptron.py` is a simple custom perceptron for an AND gate and is not part of the scikit-learn workflow.

## Expected Output
- `main.py` prints the accuracy of the trained classifier.
- `perceptron.py` prints the outputs for the AND gate cases.
>>>>>>> 6bf0342 (perceptron)
