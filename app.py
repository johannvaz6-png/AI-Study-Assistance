from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    question = request.json["question"].lower()

    if "python" in question:
        answer = "Python is a powerful and easy-to-learn programming language. It is widely used in web development, data science, and artificial intelligence."

    elif "ai" in question or "artificial intelligence" in question:
        answer = "Artificial Intelligence (AI) allows machines to think and learn like humans. It is used in chatbots, self-driving cars, and smart assistants."

    elif "html" in question or "web page" in question:
        answer = "HTML stands for HyperText Markup Language. It is used to create and structure web pages and is the backbone of every website."

    elif "math" in question or "mathematics" in question:
        answer = "Mathematics is the study of numbers, shapes, and patterns. It is important for problem-solving and is used in science, engineering, and daily life."

    elif "machine learning" in question:
        answer = "Machine Learning is a branch of AI where systems learn from data and improve automatically without being explicitly programmed."

    elif "science" in question:
        answer = "Science helps us understand the natural world through observation and experiments. It includes subjects like physics, chemistry, and biology."

    elif "hello" in question or "hi" in question:
        answer = "Hello! I'm your AI Study Assistant. You can ask me questions about Python, AI, HTML, Math, and more."

    else:
        answer = "I'm not sure about that yet. Try asking about Python, AI, Math, HTML, or Machine Learning."

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)