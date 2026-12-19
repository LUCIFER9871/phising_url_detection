import joblib
import streamlit as st
from nltk.tokenize import RegexpTokenizer
from nltk.stem.snowball import SnowballStemmer

tk = RegexpTokenizer(r'[A-Za-z]+')
stemmer = SnowballStemmer('english')

def preprocess(url):
    return ' '.join(stemmer.stem(t) for t in tk.tokenize(url.lower()))

@st.cache_resource
def load_model():
    return joblib.load('phishing_model.joblib')

st.title('Phishing URL Detector')
url = st.text_input('Paste a URL')
if st.button('Check') and url:
    label = load_model().predict([preprocess(url)])[0]
    if label == 'bad':
        st.error('Likely PHISHING')
    else:
        st.success('Looks safe')
