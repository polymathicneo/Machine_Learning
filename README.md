# Machine Learning

This repository is organized by resource type:

## Repository layout

- `code/` - Jupyter notebooks and executable examples.
- `datasets/` - CSV datasets used by the notebooks.
- `learning-pdfs/` - Machine learning reference and learning PDFs.
- `Pickles File/` - Heart Disease Prediction Streamlit app (`app.py`) and serialized model artifacts (`Logistic_Reg_heart.pkl`, `scaler.pkl`, `columns.pkl`).
- `requirements.txt` - Python dependencies for the Streamlit app.

The generated `.ipynb_checkpoints/` files are not tracked.

## Heart Disease Prediction App

A Streamlit web app powered by a Logistic Regression model trained on the heart disease dataset.

- **Live App:** https://heart-prediction-neo.streamlit.app/

### Run locally

```bash
pip install -r requirements.txt
streamlit run "Pickles File/app.py"
```

### Streamlit Community Cloud configuration

- **Repository:** `polymathicneo/Machine_Learning`
- **Branch:** `main`
- **Main file path:** `Pickles File/app.py`

## Contributors

- **Neo Sedai** ([@polymathicneo](https://github.com/polymathicneo))
- <img src="assets/antigravity-logo.svg" alt="Google Antigravity" width="22" align="absmiddle" /> **Google Antigravity** — AI coding assistant
