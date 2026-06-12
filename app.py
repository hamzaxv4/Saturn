from flask import Flask, request, jsonify
from flask_cors import CORS
import requests  # مهم جدًا!

app = Flask(__name__)
CORS(app)

API_KEY = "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"
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('prompt', '')
    
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "user", "content": user_message}
        ]
    }
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(GROQ_URL, json=payload, headers=headers)
        response_data = response.json()
        ai_response = response_data['choices'][0]['message']['content']
        return jsonify({"response": ai_response})
        
    except Exception as e:
        return jsonify({"response": f"❌ خطأ: {str(e)}"})

if __name__ == '__main__':
    app.run(port=5000, debug=True)