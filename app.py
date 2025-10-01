import os
import gdown
from flask import Flask, render_template, request
import tensorflow as tf

app = Flask(__name__)

# Path where model will be stored
MODEL_DIR = "model"
MODEL_PATH = os.path.join(MODEL_DIR, "model.h5")

# Google Drive File ID (replace with your own)
FILE_ID = "1AbCdEfGhIjKlMnOpQR"
URL = f"https://drive.google.com/uc?id={FILE_ID}"

# Ensure model folder exists
os.makedirs(MODEL_DIR, exist_ok=True)

# Download if not already present
if not os.path.exists(MODEL_PATH):
    print("Downloading model...")
    gdown.download(URL, MODEL_PATH, quiet=False)

# Load the model
model = tf.keras.models.load_model(MODEL_PATH)

@app.route("/")
def index():
    return render_template("index.html")

# Example route
@app.route("/predict", methods=["POST"])
def predict():
    # Handle uploaded file / input here
    return "Prediction logic here!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
