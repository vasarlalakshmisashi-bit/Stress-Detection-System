from flask import Flask, request, jsonify
from flask_cors import CORS
from deepface import DeepFace
import cv2
import numpy as np
import base64

app = Flask(__name__)
CORS(app)

def decode_base64_image(base64_str):
    base64_str = base64_str.split(',')[1]
    img_data = base64.b64decode(base64_str)
    np_arr = np.frombuffer(img_data, np.uint8)
    return cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    img = decode_base64_image(data['image'])

    result = DeepFace.analyze(img, actions=['emotion'], enforce_detection=False)[0]
    emotion = result['dominant_emotion']

    stressed = ['angry', 'sad', 'fear', 'disgust']
    stress = "Stressed" if emotion in stressed else "Not Stressed"

    tips = []
    if stress == "Stressed":
        tips = [
            "Take deep breaths",
            "Go for a walk",
            "Listen to calming music",
            "Practice meditation",
            "Reduce screen time"
        ]

    return jsonify({"emotion": emotion, "stress": stress, "tips": tips})

if __name__ == "__main__":
    app.run(debug=True)
