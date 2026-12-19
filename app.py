
from flask import Flask, render_template, request, jsonify
import json
import nltk
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Download required NLTK data
nltk.download('punkt', quiet=True)

# Load FAQs from JSON file
with open("faqs.json", "r", encoding="utf-8") as file:
    data = json.load(file)

faqs = data["faqs"]

# Text preprocessing function
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    tokens = nltk.word_tokenize(text)
    return " ".join(tokens)

# Prepare FAQ questions
questions = [faq["question"] for faq in faqs]

processed_questions = [
    preprocess_text(question) for question in questions
]

# Convert questions into TF-IDF vectors
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(processed_questions)

# Chatbot response function
def get_answer(user_question):

    processed_user_question = preprocess_text(user_question)

    user_vector = vectorizer.transform([processed_user_question])

    similarity = cosine_similarity(user_vector, faq_vectors)

    best_match_index = similarity.argmax()
    best_score = similarity[0][best_match_index]

    if best_score < 0.20:
        return "Sorry, I don't understand your question. Please ask something related to Computer FAQs."

    return faqs[best_match_index]["answer"]

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Chatbot API
@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json.get("message", "")

    if not user_message.strip():
        return jsonify({"answer": "Please enter a question."})

    answer = get_answer(user_message)

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)