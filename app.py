from flask import Flask, render_template, request
import pickle
import re
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

# Initialize Flask
app = Flask(__name__)

# Load model & vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Preprocessing
port_stem = PorterStemmer()
stop_words = set(stopwords.words('english'))

def stemming(content):
    content = re.sub('[^a-zA-Z]', ' ', content)  # keep only letters
    content = content.lower()
    content = content.split()
    content = [port_stem.stem(word) for word in content if word not in stop_words]
    return ' '.join(content)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        news = request.form['news']  # input from form
        processed_news = stemming(news)
        vector_input = vectorizer.transform([processed_news])
        prediction = model.predict(vector_input)[0]

        # Adjust if your dataset labels are reversed (0=fake, 1=real)
        if prediction == 0:
            result = "❌ Fake News"
        else:
            result = "✅ Real News"

        return render_template('index.html', prediction=result, user_input=news)

if __name__ == "__main__":
    app.run(debug=True)
