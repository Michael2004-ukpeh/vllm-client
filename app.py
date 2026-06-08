from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)

client = OpenAI(
    # api_key="bla bla",
    base_url="http://localhost:8000/v1"
)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json

    response = client.chat.completions.create(
        model="Qwen/Qwen2.5-0.5B-Instruct",
        messages=[
            {
                "role": "user",
                "content": data["message"]
            }
        ]
    )

    return jsonify({
        "response": response.choices[0].message.content
    })

if __name__ == "__main__":
    app.run(debug=True)