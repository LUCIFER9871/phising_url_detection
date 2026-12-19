# Phishing URL Detection

A machine learning project that detects phishing URLs. URLs are cleaned, tokenized, stemmed and converted into numerical features with CountVectorizer, then classified as **good** or **bad** (phishing). Three models are compared and the best one powers a Streamlit app. The goal is to flag malicious URLs before users visit harmful websites.

![App screenshot](screenshot.png)

**Live demo:** add your Streamlit link here

## Features 🚀

- URL-based phishing detection on about 507K unique labeled URLs
- Regex tokenization and stemming of URL text
- CountVectorizer (Bag-of-Words) features
- Compares Logistic Regression, Multinomial Naive Bayes and Linear SVM
- Evaluation with accuracy, precision, recall, F1 and confusion matrix
- Duplicate removal, stratified split and a Pipeline to avoid data leakage
- Real-time URL prediction through a Streamlit app

## Results 📊

| Model | Accuracy | Phishing Precision | Phishing Recall | Phishing F1 |
|---|---|---|---|---|
| Logistic Regression | 96.55% | 96.63% | 87.74% | 91.97% |
| Multinomial Naive Bayes | 96.13% | 95.49% | 86.92% | 91.00% |
| **Linear SVM** | **97.27%** | **96.68%** | **91.02%** | **93.77%** |

Evaluated on a stratified 20% test set (101,439 URLs, 22,860 phishing). Linear SVM is the best model and is used in the app.

## Tech Stack 🛠

Python, Pandas, NumPy, NLTK, Scikit-learn, Matplotlib, Seaborn, Streamlit, Jupyter Notebook

## Run it

```bash
pip install -r requirements.txt
```

1. Place `phishing_site_urls.csv` in the project folder.
2. Run all cells in `Phishing_detection_project_updated.ipynb` to train and save the model.
3. Start the app: `streamlit run app.py`

## Author

Shantanu Kumar Sharma | [LinkedIn](https://linkedin.com/in/shantanu-kr-sharma-153940383) | [GitHub](https://github.com/LUCIFER9871)
