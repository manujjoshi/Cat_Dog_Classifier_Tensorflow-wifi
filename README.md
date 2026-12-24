# 🐾 Image Classification Web App (Dog & Cat)

A web app that identifies whether an uploaded image is a cat or a dog, built with a Convolutional Neural Network (CNN) and served through a Flask app.

---

## 📌 What this project does

Upload a photo through the web interface, and the app runs it through a trained deep learning model to classify it as a Cat or a Dog, showing the result with a confidence indicator.

---

## 🧠 How it was built

### 1. Data preparation

- Used the Kaggle "Dogs vs Cats" dataset (~25,000 images)
- Cleaned the dataset by removing files that weren't valid decodable JPEGs
- Split into training and validation sets

### 2. Model — CNN built from scratch

- Built using TensorFlow/Keras
- Architecture: 3 convolutional + max-pooling blocks, followed by dense layers with dropout
- Achieved ~88% validation accuracy

### 3. Deployment

- Wrapped the trained model in a Flask web application
- Built a custom-styled upload interface (a "pet passport verification" themed UI)
- Model loads once at server startup, then processes each uploaded image: resize, normalize, predict

---

## 🛠️ Tech stack

- **Model training**: Python, TensorFlow/Keras, trained on Google Colab (GPU)
- **Backend**: Flask
- **Frontend**: HTML, CSS, JavaScript (vanilla, no framework)

---

## 📂 Project structure

```
Cat_Dog_App/
    app.py                  # Flask server and prediction logic
    cat_dog_model.h5        # Trained CNN model
    templates/
        index.html          # Upload interface
    static/
        uploads/             # Temporary storage for uploaded images
```

---

## ▶️ How to run locally

**Install dependencies:**
```
pip install flask tensorflow
```

**Run the app:**
```
python app.py
```

Open http://localhost:5000 in your browser, upload an image, and click Predict.

---

## 📈 What I learned

- Building and training a CNN from scratch, including diagnosing overfitting through validation loss trends
- Data augmentation techniques to improve generalization
- Debugging real-world issues: corrupted dataset files, stale file references after cleanup, environment/PATH conflicts between Python installations, and process management (port conflicts from multiple running server instances)
- Wrapping a trained ML model in a Flask API for real-world use
- The importance of verifying each step (data, model state, running processes) rather than assuming previous steps worked correctly

---

## ⚠️ Notes & Limitations

- The models were trained on limited datasets; predictions may vary with unseen or poor-quality images.
- Flask app runs locally by default; online deployment may require additional setup (e.g., Render, Hugging Face, or Streamlit).
- Model files (.h5) are large and hosted externally on Google Drive. Ensure you download them before running predictions.
- Current version supports only cats and dogs.
