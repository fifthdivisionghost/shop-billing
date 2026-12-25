<div align="center">

# 🧾 Shop Billing

**A counter billing program that prints a formatted receipt with a discount rule, plus a slab-rate electricity bill function.**

<a href="https://github.com/fifthdivisionghost/shop-billing/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/shop-billing/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-fb7185?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-fb7185?style=flat-square">

<img src="assets/demo.svg" alt="Shop Billing running in a terminal">

</div>

## ✨ Features

- Aligned receipt with item, quantity and amount columns
- 10% discount on totals above 1000
- Slab-rate electricity bill function in `billing.py`

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/shop-billing.git
cd shop-billing
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`Conditions` · `Loops` · `Tuples` · `Dictionaries` · `f-string formatting`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`billing.py`](billing.py) | The logic, with no input or printing |
| [`main.py`](main.py) | Prompts and printing |
| [`test_billing.py`](test_billing.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
