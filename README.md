# 📸 Image Classifier Web App

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_svg)](https://huggingface.co/spaces/AbhilashaManjeet/image-specifier-am)
[![HuggingFace Spaces](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Spaces-blue)](https://huggingface.co/spaces/AbhilashaManjeet/image-specifier-am)

A real-time image classification web application built with **PyTorch** and **ResNet50**. This tool leverages deep learning to identify 1,000 different object categories from any uploaded photo with high precision.

---

## 🚀 Live Demo
Experience the model in action here: **[Try it on HuggingFace Spaces](https://huggingface.co/spaces/AbhilashaManjeet/image-specifier-am)**

---

## ✨ Features
* **Instant Classification:** Seamlessly classifies images into 1,000 ImageNet categories.
* **Multi-Format Support:** Upload any image in `JPG`, `JPEG`, or `PNG` format.
* **Deep Insights:** Displays the **Top 5 predictions** alongside their specific confidence scores.
* **Visual Feedback:** Color-coded results based on the model's confidence levels for better UI/UX.

---

## 🛠️ Tech Stack
* **Language:** Python
* **Deep Learning:** PyTorch, Torchvision (ResNet50)
* **Web Framework:** Streamlit
* **Image Processing:** Pillow (PIL)

---

## ⚙️ How it Works
1.  **Preprocessing:** The uploaded image is automatically resized to $224 \times 224$ pixels and normalized to match ImageNet standards.
2.  **Inference:** A pre-trained **ResNet50** model processes the tensor to calculate probability distributions across 1,000 classes.
3.  **Output:** The app extracts the top 5 indices and maps them to human-readable labels.

---

## 💻 Local Setup

Follow these steps to run the application on your local machine:

1.  **Clone the Repository**
    ```bash
    git clone [https://github.com/iotabhi/image-classifier-.git](https://github.com/iotabhi/image-classifier-.git)
    cd image-classifier
    ```

2.  **Install Dependencies**
    ```bash
    pip install torch torchvision streamlit Pillow
    ```

3.  **Launch the App**
    ```bash
    streamlit run streamlit_app.py
    ```

---

## 🧠 About the Model
The app uses **ResNet50**, a residual deep learning network pre-trained on the ImageNet dataset. It is highly effective at recognizing:
* **Animals & Nature** (Dogs, Cats, Birds)
* **Vehicles** (Cars, Boats, Airplanes)
* **Everyday Objects** (Furniture, Electronics, Food)

*Note: The model performs best with clear photos where a single object is the primary focus.*

---

## 👤 Author
**Abhilasha Manjeet**
* [LinkedIn](https://linkedin.com/in/abhilashamanjeet)
* [HuggingFace](https://huggingface.co/AbhilashaManjeet)
* [GitHub](https://github.com/iotabhi)
