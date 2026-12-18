# phising_url_detection
This project phishing URLs detect  Machine Learning model. URLs are transformed into numerical features   tokenization techniques and classified using a Logistic Regression model.  The goal is to identify malicious URLs before users visit potentially harmful websites.
# Features 🚀
URL-based phishing detection
Character-level tokenization
CountVectorizer support
Logistic Regression classifier
Model evaluation using standard metrics
Predict phishing URLs in real time
# **Phishing URL Detection – Actual Model Execution Results**

All 3 models successfully executed

I ran your **newly uploaded&#x20;**`Phishing_detection_updated.ipynb` against the newly uploaded `phishing_site_urls(1).csv`.

Good news: **Linear SVM completed successfully on the full training dataset.** It did not require the earlier reduced-sample experiment.

## **1. Dataset information**

| Description                 | Result  |
| --------------------------- | ------- |
| Original dataset records    | 549,346 |
| Duplicate URLs removed      | 42,151  |
| Final unique records        | 507,195 |
| Training records (80%)      | 405,756 |
| Testing records (20%)       | 101,439 |
| Legitimate URLs in test set | 78,579  |
| Phishing URLs in test set   | 22,860  |

**Experimental configuration**

- Preprocessing: RegexpTokenizer and Snowball Stemmer
- Feature extraction: CountVectorizer
- Train/test split: 80:20
- Random state: 42
- Models: Logistic Regression, Multinomial Naive Bayes, Linear SVM

## **2. Complete model comparison**


**Best-performing model**

Winner

# **97.27%**

**Linear SVM accuracy**

91.02% phishing recall · 93.77% phishing F1-score

## **3. Confusion matrices**

### **Logistic Regression**

| Actual / Predicted | Phishing | Legitimate |
| ------------------ | -------- | ---------- |
| Phishing           | 20,057   | 2,803      |
| Legitimate         | 700      | 77,879     |

### **Multinomial Naive Bayes**

| Actual / Predicted | Phishing | Legitimate |
| ------------------ | -------- | ---------- |
| Phishing           | 19,869   | 2,991      |
| Legitimate         | 939      | 77,640     |

### **Linear SVM**

| Actual / Predicted | Phishing | Legitimate |
| ------------------ | -------- | ---------- |
| Phishing           | 20,808   | 2,052      |
| Legitimate         | 714      | 77,865     |

## **4. Model execution time**

Approximate measured execution time for fitting and predicting, excluding initial data loading and preprocessing.

| Model                   | Execution time |
| ----------------------- | -------------- |
| Logistic Regression     | 22.03 seconds  |
| Multinomial Naive Bayes | 7.35 seconds   |
| Linear SVM              | 22.36 seconds  |

## **5. Accuracy comparison**

Actual model accuracy on the full stratified test set.

90%92.5%95%97.5%100%Logistic RegressionNaive BayesLinear SVM

## **6. Final conclusion**

**Linear SVM is the best-performing model in this experiment.**

Reasons:

1. Highest accuracy: 97.27%.
2. Highest phishing precision: 96.68%.
3. Highest phishing recall: 91.02%.
4. Highest phishing F1-score: 93.77%.
5. Lowest phishing false negatives: 2,052.

It correctly detected 20,808 out of 22,860 phishing URLs.

## **7. Updated README results table**

You can replace your previous README model evaluation section with this:

## 📊 Model Performance Results

Three machine learning classification algorithms were trained and evaluated on the phishing URL dataset using an 80:20 stratified train-test split.

### Model Comparison

| Model                   | Accuracy   | Precision (Phishing) | Recall (Phishing) | F1-Score (Phishing) |
| ----------------------- | ---------- | -------------------- | ----------------- | ------------------- |
| Logistic Regression     | 96.55%     | 96.63%               | 87.74%            | 91.97%              |
| Multinomial Naive Bayes | 96.13%     | 95.49%               | 86.92%            | 91.00%              |
| Linear SVM              | **97.27%** | **96.68%**           | **91.02%**        | **93.77%**          |

### Best Performing Model

Linear SVM achieved the highest overall accuracy of **97.27%** and the highest phishing-class F1-score of **93.77%**.

Based on these experimental results, Linear SVM was selected as the best-performing classification algorithm.

*Evaluation was performed on a random stratified test split. Performance on previously unseen domains requires further testing.*

**Final result: Linear SVM – 97.27% accuracy.**
🛠 Tech Stack
Python
Pandas
NumPy
Tokenization
Scikit-learn
Jupyter Notebook
