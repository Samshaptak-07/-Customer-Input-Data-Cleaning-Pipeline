import streamlit as st
import re, emoji, html
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import nltk

# Make sure required resources are downloaded
nltk.download("punkt")
nltk.download("stopwords")
nltk.download("punkt_tab")


# Load stopwords
stop_words = set(stopwords.words("english"))

def text_processing(text):
    # lowercase
    text = text.lower()
    
    # decode HTML entities
    text = html.unescape(text)
    
    # remove HTML tags
    text = re.sub(r"<.*?>", " ", text)
    
    # remove URLs
    text = re.sub(r"http\S+|www\S+", "", text)
    
    # remove emojis
    text = emoji.replace_emoji(text, replace="")
    
    # normalize repeated characters
    text = re.sub(r"(.)\1{2,}", r"\1\1", text)
    
    # tokenize
    tokens = word_tokenize(text)
    
    # stopword removal
    tokens = [word for word in tokens if word not in stop_words and word.isalnum()]
    
    return " ".join(tokens)

# Streamlit UI
st.title("🧹 Text Cleaning App (NLTK Version)")

uploaded_file = st.file_uploader("Upload a text file", type=["txt"])

if uploaded_file:
    text = uploaded_file.read().decode("utf-8")
    processed = text_processing(text)

    st.subheader("🔹 Cleaned Text")
    st.text_area("Output", processed, height=200)

    st.download_button("⬇️ Download Cleaned File", processed, file_name="processed_output.txt")
