from flask import Flask, render_template, request, redirect, url_for
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

app = Flask(__name__)

# Load model
MODEL_PATH = "asd_model.h5"
model = load_model(MODEL_PATH)

# Home → Login page
@app.route('/')
def home():
    return render_template("login.html")

# Login Page
@app.route('/login', methods=['POST'])
def login():
    email = request.form['email']
    password = request.form['password']

    if email.strip() == "" or password.strip() == "":
        return "Invalid Login Details"

    return redirect(url_for('index'))

# Register page
@app.route('/register')
def register():
    return render_template("register.html")

# Register POST
@app.route('/register', methods=['POST'])
def register_post():
    return redirect(url_for('home'))

# Main upload page
@app.route('/index')
def index():
    return render_template("index.html")

# Prediction Route
@app.route('/predict', methods=['POST'])
def predict():
    img_file = request.files['image']

    if img_file:
        img_path = "uploaded.jpg"
        img_file.save(img_path)

        # Preprocess image
        img = image.load_img(img_path, target_size=(224, 224))
        img = image.img_to_array(img)
        img = img.reshape(1, 224, 224, 3)
        img = img / 255.0

        prediction = model.predict(img)[0][0]

        result = "autistic" if prediction >= 0.5 else "non-autistic"

        return {"class": result}

    return {"error": "no file"}

# Result Page
@app.route('/result/<result>')
def result_page(result):
    return render_template("result.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
