from flask import Flask, request, jsonify, send_from_directory
import openai
import os
import base64

app = Flask(__name__)
openai.api_key = os.getenv("OPENAI_API_KEY")

# 🎵 Sample pieces
PIECES = [
    "Moonlight Sonata – Beethoven",
    "Clair de Lune – Debussy",
    "The Four Seasons – Vivaldi",
    "Raga Bhairav – Traditional Indian",
    "Cello Suite No.1 – Bach"
]

# ----------------- ROUTES -----------------
@app.route("/api/pieces", methods=["GET"])
def get_pieces():
    return jsonify({"pieces": PIECES})

@app.route("/api/compare_music", methods=["POST"])
def compare_music():
    data = request.json
    piece = data.get("piece")
    recording_b64 = data.get("recording")
    
    # Decode Base64 (if needed for processing)
    audio_bytes = base64.b64decode(recording_b64)

    # For now, fake feedback — replace with actual AI music analysis
    feedback = f"Your performance of '{piece}' shows good rhythm, but watch dynamics and tempo."
    return jsonify({"feedback": feedback})

@app.route("/api/generate_image", methods=["POST"])
def generate_image():
    data = request.json
    piece = data.get("piece")
    mood = data.get("mood")
    description = data.get("description")

    prompt = f"Artistic visualization of '{piece}', mood: {mood}, description: {description}"
    print("generate_image prompt:", prompt)
    try:
        response = openai.images.generate(
            model="gpt-image-1",
            prompt=prompt,
            size="1024x1024"
        )
        image_url = response.data[0].url
        print("Generated image URL:", image_url)
        return jsonify({"image_url": image_url})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

if __name__ == "__main__":
    app.run(debug=True)
