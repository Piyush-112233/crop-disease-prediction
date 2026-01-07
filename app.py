import os
from PIL import Image
import numpy as np
import sqlite3
import tensorflow as tf
# Add request, redirect,' url_for, flash to imports
from flask import Flask, render_template, request, redirect, url_for, flash
def init_db():
    conn = sqlite3.connect('contact.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

app = Flask(__name__)
# Add a secret key for flash messages
app.secret_key = b'_5#y2L"F4Q8z\n\xec]/' # You can generate your own random key

# Set up working directory and model path
working_dir = os.path.dirname(os.path.abspath(__file__))
model_path = f"{working_dir}/plant_disease_prediction_model.h5"

# Load the pre-trained model
# Error handling for model loading is good practice
try:
    model = tf.keras.models.load_model(model_path)
except Exception as e:
    print(f"Error loading model: {e}")
    # Handle the error appropriately, maybe exit or use a dummy model
    model = None # Set model to None if loading fails

# List of classes (Ensure this matches your model exactly)
classes = ['Apple___Apple_scab',
           'Apple___Black_rot',
           'Apple___Cedar_apple_rust',
           'Apple___healthy',
           'Blueberry___healthy',
           'Cherry_(including_sour)___Powdery_mildew',
           'Cherry_(including_sour)___healthy',
           'Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot',
           'Corn_(maize)___Common_rust_',
           'Corn_(maize)___Northern_Leaf_Blight',
           'Corn_(maize)___healthy',
           'Grape___Black_rot',
           'Grape___Esca_(Black_Measles)',
           'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
           'Grape___healthy',
           'Orange___Haunglongbing_(Citrus_greening)',
           'Peach___Bacterial_spot',
           'Peach___healthy',
           'Pepper,_bell___Bacterial_spot',
           'Pepper,_bell___healthy',
           'Potato___Early_blight',
           'Potato___Late_blight',
           'Potato___healthy',
           'Raspberry___healthy',
           'Soybean___healthy',
           'Squash___Powdery_mildew',
           'Strawberry___Leaf_scorch',
           'Strawberry___healthy',
           'Tomato___Bacterial_spot',
           'Tomato___Early_blight',
           'Tomato___Late_blight',
           'Tomato___Leaf_Mold',
           'Tomato___Septoria_leaf_spot',
           'Tomato___Spider_mites Two-spotted_spider_mite',
           'Tomato___Target_Spot',
           'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
           'Tomato___Tomato_mosaic_virus',
           'Tomato___healthy']

# Function to Load and Preprocess the Image using Pillow
def load_and_preprocess_image(image_path, target_size=(224, 224)):
    try:
        img = Image.open(image_path)
        # Handle potential RGBA images (convert to RGB)
        if img.mode == 'RGBA':
            img = img.convert('RGB')
        img = img.resize(target_size)
        img_array = np.array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array.astype('float32') / 255.
        return img_array
    except Exception as e:
        print(f"Error processing image {image_path}: {e}")
        return None

# Function to Predict the Class of an Image
def predict_image_class(model, image_path):
    # Check if model loaded successfully
    if model is None:
        return "Error: Model not loaded."
    preprocessed_img = load_and_preprocess_image(image_path)
    if preprocessed_img is None:
        return "Error: Could not process image."
    try:
        predictions = model.predict(preprocessed_img)
        predicted_class_index = np.argmax(predictions, axis=1)[0]
        # Basic check if index is valid
        if 0 <= predicted_class_index < len(classes):
             predicted_class_name = classes[predicted_class_index]
             return predicted_class_name
        else:
            return "Error: Prediction index out of bounds."
    except Exception as e:
        print(f"Error during prediction: {e}")
        return "Error: Prediction failed."


@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        # print("Received POST request for image upload") # More specific print
        if 'file' not in request.files:
            # print("No file part in request")
            flash('No file part selected.', 'error')
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            # print("No selected file")
            flash('No image selected for upload.', 'error')
            return redirect(request.url)
        if file:
            try:
                # Ensure static directory exists
                static_dir = os.path.join(working_dir, 'static')
                if not os.path.exists(static_dir):
                    os.makedirs(static_dir)

                # Use a secure filename and create the full path
                # from werkzeug.utils import secure_filename # Import if needed
                # filename = secure_filename(file.filename) # Good practice
                filename = file.filename # Simpler for now
                file_path = os.path.join(static_dir, filename)

                # print(f"Saving file to {file_path}")
                file.save(file_path)
                label = predict_image_class(model, file_path)
                return render_template('app.html', label=label, file_path=filename) # Pass only filename
            except Exception as e:
                 print(f"Error processing upload: {e}")
                 flash('An error occurred during upload or prediction.', 'error')
                 return redirect(request.url)

    # For GET request
    return render_template('app.html')

# --- NEW ROUTE for Contact Form ---
@app.route('/contact', methods=['POST'])
def handle_contact_form():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')

    if not name or not email or not message:
        flash('All fields are required.', 'error')
        return redirect(url_for('upload_file'))

    try:
        conn = sqlite3.connect('contact.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO messages (name, email, message) VALUES (?, ?, ?)', (name, email, message))
        conn.commit()
        conn.close()
        flash('Thank you for your message! We will get back to you soon.', 'success')
    except Exception as e:
        print(f"Database error: {e}")
        flash('There was an error saving your message.', 'error')

    return redirect(url_for('upload_file'))

# Run the app
if __name__ == '__main__':
    init_db()  # Initialize the database
    app.run(debug=True) # Keep debug=True for development 