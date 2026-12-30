# MaintenAI: Predicting Machine Failure using AI

This is my IBM AI/ML project. The goal is to check machine readings and predict if a machine may fail, so it can be repaired early.

> **Current progress:** The data is loaded and prepared. Models and dashboard are coming next.

## About the Data
I use the [AI4I 2020 dataset](https://doi.org/10.24432/C5HS5C) from the UCI Machine Learning Repository (license: CC BY 4.0).

The data is **artificial** (computer-made). It is not from real machines.

- Total records: 10,000
- Failed machines: 339 (about 3%)
- Missing values: none
- Duplicate rows: none

**The model will look at:**
- Product type (L, M or H)
- Air temperature
- Process temperature
- Rotation speed
- Torque (turning force)
- Tool wear (how long the tool has been used)

**The model will predict:** Will the machine fail? (0 = No, 1 = Yes)

## How the Data is Prepared
1. Remove ID columns, because they do not help in prediction.
2. Remove the failure type columns (TWF, HDF, PWF, OSF, RNF), because they give away the answer.
3. Change product type (L, M, H) into numbers.
4. Bring all number columns to a similar scale.
5. Use 80% of the data for training and 20% for testing.

## Files in this Project
```
predictive-maintenance/
├── config.py              # settings
├── explore.py             # shows data details
├── requirements.txt       # libraries needed
├── data/
│   └── ai4i2020.csv       # dataset
└── src/
    ├── __init__.py
    ├── data_loader.py     # reads the data
    └── preprocessing.py   # prepares the data
```

## How to Run
You need Python 3.10 or newer.

```bash
git clone https://github.com/YOUR_USERNAME/predictive-maintenance.git
cd predictive-maintenance
python -m venv venv
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python explore.py
```

## Work Plan
- [x] Load the data
- [x] Prepare the data
- [ ] Train the models (Logistic Regression, Decision Tree, Random Forest, SVM)
- [ ] Compare the models
- [ ] Predict machine failure
- [ ] Find unusual machine behaviour (K-Means)
- [ ] Build the dashboard (Streamlit)
- [ ] Testing and final report

## Limitations
- The data is artificial, so results may be different on real machines.
- Very few machines fail in this data, so accuracy alone can mislead.
- It cannot tell the exact date when a machine will fail.