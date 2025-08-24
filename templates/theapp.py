from flask import Flask, request, jsonify, send_from_directory
from transformers import ViTFeatureExtractor, ViTForImageClassification
from PIL import Image
import torch
import os

app = Flask(__name__, static_url_path='', static_folder='.')

# Load model and extractor
extractor = ViTFeatureExtractor.from_pretrained('google/vit-base-patch16-224')
model = ViTForImageClassification.from_pretrained('google/vit-base-patch16-224')
transform = extractor.transforms()

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/classify', methods=['POST'])
def classify_image():
    file = request.files['file']
    image = Image.open(file.stream).convert("RGB")
    inputs = extractor(images=image, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
        predicted_class_idx = logits.argmax(-1).item()
        label = model.config.id2label[predicted_class_idx]
    return jsonify({'label': label})

if __name__ == '__main__':
    app.run(debug=True)
