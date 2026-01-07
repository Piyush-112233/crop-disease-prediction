# 🌾 Crop Disease Prediction System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange.svg)
![Flask](https://img.shields.io/badge/Flask-2.x-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

An AI-powered web application that uses deep learning to identify crop diseases from plant leaf images with high accuracy.

[Demo Video](#-demo-video) • [Features](#-features) • [Installation](#-installation) • [Usage](#-usage)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Demo Video](#-demo-video)
- [Features](#-features)
- [Dataset](#-dataset)
- [Model Architecture](#-model-architecture)
- [Tech Stack](#️-tech-stack)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Endpoints](#-api-endpoints)
- [Supported Crops & Diseases](#-supported-crops--diseases)
- [Model Performance](#-model-performance)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgements](#-acknowledgements)

---

## 🔍 Overview

This project is an **AI-powered Crop Disease Prediction System** developed for Smart India Hackathon 2024. It leverages Convolutional Neural Networks (CNN) to identify diseases in plant leaves from uploaded images. The system can detect **38 different classes** of diseases across **14 crop species**, helping farmers and agricultural professionals make quick, informed decisions.

### Key Highlights:
- ✅ Real-time disease detection from leaf images
- ✅ Support for 14 different crop types
- ✅ 38 disease classifications
- ✅ User-friendly web interface
- ✅ Contact form for user inquiries
- ✅ High accuracy CNN model trained on PlantVillage dataset

> ⚠️ **Note**: This project is under active development. Additional features and improvements are being added regularly.

---

## 🎥 Demo Video

https://github.com/user-attachments/assets/b56fab36-ef09-4e13-96c8-ff4e437f0705

---

## 🌟 Features

### Core Features
- **🤖 AI-Powered Detection**: Deep learning model trained on thousands of plant disease images
- **⚡ Real-Time Predictions**: Instant disease identification upon image upload
- **🎯 High Accuracy**: CNN-based model with optimized performance
- **📱 Responsive Design**: Works seamlessly on desktop and mobile devices
- **🖼️ Image Upload**: Simple drag-and-drop or click-to-upload interface
- **💾 Database Integration**: SQLite database for storing user inquiries
- **📧 Contact Form**: Users can submit questions and feedback

### Technical Features
- Image preprocessing and normalization
- Support for RGB and RGBA images
- Secure file handling
- Error handling and validation
- Flash messages for user feedback

---

## 📊 Dataset

The model is trained on the **PlantVillage Dataset**, which contains:
- **54,000+** images of plant leaves
- **38 different classes** (including healthy and diseased plants)
- **14 crop species**
- **Color, grayscale, and segmented** image variants

The dataset includes images in three formats:
- `color/` - RGB images
- `grayscale/` - Grayscale images
- `segmented/` - Segmented leaf images

---

## 🧠 Model Architecture

The system uses a **Convolutional Neural Network (CNN)** built with TensorFlow and Keras:

- **Input Size**: 224x224x3 (RGB images)
- **Framework**: TensorFlow/Keras
- **Model Type**: Custom CNN architecture
- **Output**: 38 classes (crop diseases + healthy states)
- **Preprocessing**: Normalization (pixel values scaled to 0-1)

---

## 🛠️ Tech Stack

### Backend
- **Python 3.8+**: Core programming language
- **Flask**: Web framework for building the application
- **TensorFlow/Keras**: Deep learning framework for model training and prediction
- **NumPy**: Numerical computing
- **Pillow (PIL)**: Image processing
- **SQLite**: Database for storing contact messages

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling
- **JavaScript**: Interactivity

### Development Tools
- **Jupyter Notebook**: Model development and experimentation
- **Kaggle API**: Dataset download

---

## 📥 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step-by-Step Setup

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd crop-disease-prediction-main
   ```

2. **Create Virtual Environment** (Recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install flask tensorflow numpy pillow
   ```

4. **Download the Dataset** (Optional - for training)
   ```bash
   # Place your kaggle.json in the appropriate location
   # Then run the notebook to download the dataset
   ```

5. **Verify Model File**
   - Ensure `plant_disease_prediction_model.h5` is present in the root directory
   - If not, train the model using `model_development.ipynb`

6. **Initialize Database**
   - The database will be automatically created when you first run the app

---

## 🚀 Usage

### Running the Application

1. **Start the Flask Server**
   ```bash
   python app.py
   ```

2. **Access the Application**
   - Open your browser and navigate to: `http://127.0.0.1:5000/`

3. **Upload an Image**
   - Click on the upload area or drag and drop a plant leaf image
   - Supported formats: JPG, JPEG, PNG
   - Wait for the prediction result

4. **View Results**
   - The system will display the predicted disease name
   - Results appear instantly after processing

### Using the Contact Form
- Scroll to the contact section
- Fill in your name, email, and message
- Submit to store your inquiry in the database

---

## 📁 Project Structure

```
crop-disease-prediction-main/
│
├── app.py                              # Flask application (main file)
├── model_development.ipynb             # Jupyter notebook for model training
├── plant_disease_prediction_model.h5   # Trained model file
├── kaggle.json                         # Kaggle API credentials (gitignored)
├── contact.db                          # SQLite database (auto-generated)
├── README.md                           # Project documentation
│
├── plantvillage-dataset/               # Dataset directory
│   └── plantvillage dataset/
│       ├── color/                      # RGB images by disease class
│       ├── grayscale/                  # Grayscale images
│       └── segmented/                  # Segmented images
│
├── static/                             # Static files
│   ├── assets/                         # Images and icons
│   ├── css/
│   │   └── styles.css                  # Application styles
│   └── uploads/                        # Uploaded images (auto-generated)
│
└── templates/                          # HTML templates
    └── app.html                        # Main application page
```

---

## 🔌 API Endpoints

### Main Routes

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Render main page with upload form |
| POST | `/` | Handle image upload and prediction |
| POST | `/contact` | Handle contact form submission |

### Request/Response Examples

**Image Upload (POST `/`)**
```
Content-Type: multipart/form-data
Body: file (image file)

Response: Rendered HTML with prediction result
```

**Contact Form (POST `/contact`)**
```
Content-Type: application/x-www-form-urlencoded
Body: name, email, message

Response: Redirect to main page with flash message
```

---

## 🌱 Supported Crops & Diseases

The system can identify the following crops and their conditions:

### 🍎 Apple
- Apple Scab
- Black Rot
- Cedar Apple Rust
- Healthy

### 🫐 Blueberry
- Healthy

### 🍒 Cherry
- Powdery Mildew
- Healthy

### 🌽 Corn (Maize)
- Cercospora Leaf Spot / Gray Leaf Spot
- Common Rust
- Northern Leaf Blight
- Healthy

### 🍇 Grape
- Black Rot
- Esca (Black Measles)
- Leaf Blight (Isariopsis Leaf Spot)
- Healthy

### 🍊 Orange
- Huanglongbing (Citrus Greening)

### 🍑 Peach
- Bacterial Spot
- Healthy

### 🌶️ Pepper (Bell)
- Bacterial Spot
- Healthy

### 🥔 Potato
- Early Blight
- Late Blight
- Healthy

### 🫐 Raspberry
- Healthy

### 🫘 Soybean
- Healthy

### 🎃 Squash
- Powdery Mildew

### 🍓 Strawberry
- Leaf Scorch
- Healthy

### 🍅 Tomato
- Bacterial Spot
- Early Blight
- Late Blight
- Leaf Mold
- Septoria Leaf Spot
- Spider Mites (Two-Spotted Spider Mite)
- Target Spot
- Tomato Yellow Leaf Curl Virus
- Tomato Mosaic Virus
- Healthy

**Total**: 14 Crops, 38 Classes

---

## 📈 Model Performance

- **Input Resolution**: 224x224 pixels
- **Training Dataset**: PlantVillage (54,000+ images)
- **Architecture**: Convolutional Neural Network
- **Framework**: TensorFlow/Keras

> 📝 **Note**: For detailed training metrics, accuracy, and loss curves, refer to the `model_development.ipynb` notebook.

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the Repository**
2. **Create a Feature Branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit Your Changes**
   ```bash
   git commit -m "Add some AmazingFeature"
   ```
4. **Push to the Branch**
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open a Pull Request**

### Areas for Contribution
- 🔬 Improve model accuracy
- 🎨 Enhance UI/UX design
- 📱 Add mobile app support
- 🌐 Add multi-language support
- 📊 Add visualization dashboards
- 🧪 Add unit tests
- 📚 Improve documentation

---

## 📄 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- **PlantVillage Dataset**: For providing comprehensive crop disease images
- **TensorFlow/Keras**: For the deep learning framework
- **Flask**: For the web framework
- **Smart India Hackathon 2024**: For the opportunity and motivation

---

## 📚 Resources & Documentation

- [TensorFlow Documentation](https://www.tensorflow.org/learn)
- [Keras Documentation](https://keras.io/)
- [Flask Documentation](https://flask.palletsprojects.com/en/latest/)
- [Python Documentation](https://docs.python.org/3/)
- [PlantVillage Dataset](https://www.kaggle.com/datasets/emmarex/plantdisease)

---

## 📞 Contact

For questions, suggestions, or collaborations, please use the contact form in the application or open an issue on GitHub.

---

<div align="center">

**Made with ❤️ for Smart India Hackathon 2024**

⭐ If you find this project helpful, please consider giving it a star!

</div>
