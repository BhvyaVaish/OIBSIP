from flask import Flask, render_template, request
import pickle
import nltk
import string

from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
from nltk.tokenize import word_tokenize

# ---------------------------------------
# Download required NLTK resources
# ---------------------------------------

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

# ---------------------------------------
# Initialize Flask App
# ---------------------------------------

app = Flask(__name__)

# ---------------------------------------
# Initialize Stemmer
# ---------------------------------------

ps = PorterStemmer()

# ---------------------------------------
# Text Preprocessing Function
# ---------------------------------------

def transform_text(text):

    text = text.lower()

    text = word_tokenize(text)

    words = []

    for word in text:

        if word.isalnum():

            words.append(word)

    cleaned_words = []

    stop_words = set(stopwords.words("english"))

    for word in words:

        if word not in stop_words and word not in string.punctuation:

            cleaned_words.append(word)

    stemmed_words = []

    for word in cleaned_words:

        stemmed_words.append(ps.stem(word))

    return " ".join(stemmed_words)


# ---------------------------------------
# Load Model & Vectorizer
# ---------------------------------------

model = pickle.load(open("spam_model.pkl", "rb"))

vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# ---------------------------------------
# Home Page
# ---------------------------------------

@app.route("/")

def home():

    return render_template("index.html")


# ---------------------------------------
# Prediction
# ---------------------------------------

@app.route("/predict", methods=["POST"])
def predict():

    print("Predict route reached")

    message = request.form["message"]

    print(message)

    cleaned_message = transform_text(message)

    print(cleaned_message)

    vector = vectorizer.transform([cleaned_message])

    prediction = model.predict(vector)[0]

    print(prediction)

    return render_template(
        "result.html",
        prediction=prediction,
        message=message
    )


# ---------------------------------------
# Run App
# ---------------------------------------

if __name__ == "__main__":

    app.run(debug=True)