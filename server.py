import google.generativeai as genai
from flask import Flask, request, jsonify
from flask_cors import CORS

# کلید API خودت رو اینجا وارد کن
genai.configure(api_key="AIzaSyDjO5FKC3LSEDmwlkCDJOI7-9v9_hyI5DY")

model = genai.GenerativeModel('gemini-pro')

app = Flask(__name__)
CORS(app) # این خط برای اجازه دادن به ارتباط سایت و سرور هست

@app.route('/ask', methods=['POST'])
def ask_ai():
    user_input = request.json.get('text', '')
    if user_input:
        response = model.generate_content(user_input)
        return jsonify({"response": response.text})
    return jsonify({"error": "No text provided"}), 400

if __name__ == '__main__':
    app.run(port=5000)