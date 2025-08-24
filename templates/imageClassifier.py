from flask import Flask, request, jsonify, send_from_directory
from transformers import ViTFeatureExtractor, ViTForImageClassification
from PIL import Image
import torch
import os

# Create Flask app
app = Flask(__name__, static_url_path='', static_folder='.')

# Load model and feature extractor from Hugging Face (no API key needed)
print("Loading model... This may take a moment the first time.")
feature_extractor = ViTFeatureExtractor.from_pretrained('google/vit-base-patch16-224')
model = ViTForImageClassification.from_pretrained('google/vit-base-patch16-224')
model.eval()  # Set model to evaluation mode

@app.route('/')
def index():
    # Serve the HTML file from the same directory
    return send_from_directory('.', 'index.html')

@app.route('/classify', methods=['POST'])
def classify_image():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['file']
    try:
        image = Image.open(file.stream).convert("RGB")
    except Exception:
        return jsonify({'error': 'Invalid image'}), 400

    # Preprocess image
    inputs = feature_extractor(images=image, return_tensors="pt")

    # Inference
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
        predicted_class_idx = logits.argmax(-1).item()
        label = model.config.id2label[predicted_class_idx]

    return jsonify({'label': label})

if __name__ == '__main__':
    app.run(debug=True)
