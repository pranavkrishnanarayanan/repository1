from flask import Flask, request, jsonify, send_from_directory
import requests
import os

app = Flask(__name__)

# Serve the frontend
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

# Image generation route
@app.route('/generate-image', methods=['POST'])
def generate_image():
    data = request.json
    piece = data.get("piece", "")
    mood = data.get("mood", "")
    desc = data.get("desc", "")

    prompt = f"An artistic digital painting inspired by the music piece '{piece}'."
    if mood:
        prompt += f" Mood: {mood}."
    if desc:
        prompt += f" Scene: {desc}."
    prompt += " Purple/teal color theme."

    try:
        response = requests.post(
            "https://api.openai.com/v1/images/generations",
            headers={
                "Authorization": f"Bearer {os.getenv('OPENAI_API_KEY')}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-image-1",
                "prompt": prompt,
                "size": "512x512"
            }
        )
        data = response.json()
        image_url = data["data"][0]["url"]
        return jsonify({"imageUrl": image_url})
    except Exception as e:
        print("Error:", e)
        return jsonify({"error": "Image generation failed"}), 500

if __name__ == "__main__":
    app.run(debug=True)
