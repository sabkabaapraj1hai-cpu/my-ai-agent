import os
from flask import Flask, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# API Key hum Render ke settings se connect karenge
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

@app.route('/')
def home():
    return "AI Agent is Online!"

@app.route('/ask', methods=['POST'])
def ask():
    data = request.json
    user_query = data.get("query")
    if not user_query:
        return jsonify({"error": "No query provided"}), 400
    
    response = model.generate_content(user_query)
    return jsonify({"answer": response.text})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))
