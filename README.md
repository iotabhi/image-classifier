# Image Classifier Web App

A real-time image classification web app built with PyTorch and ResNet50, capable of identifying 1000 object categories from any uploaded photo.

## Live Demo
[Try it on HuggingFace Spaces](https://huggingface.co/spaces/AbhilashaManjeet/image-specifier-am)

## Features
- Upload any image (JPG, JPEG, PNG)
- Instantly classifies into 1000 ImageNet categories
- Shows top 5 predictions with confidence scores
- Color-coded results based on confidence level

## Tech Stack
- Python
- PyTorch + torchvision (ResNet50)
- Streamlit
- Pillow

## How to Run Locally

1. Clone the repo
   git clone https://github.com/YOUR-USERNAME/image-classifier.git
   cd image-classifier

2. Install dependencies
   pip install torch torchvision streamlit Pillow

3. Run the app
   streamlit run streamlit_app.py

## How it Works
1. User uploads an image
2. Image is resized to 224x224 and normalized
3. ResNet50 (pre-trained on ImageNet) runs inference
4. Top 5 predictions with confidence scores are displayed

## Model
ResNet50 pre-trained on ImageNet — 1000 object categories including animals, vehicles, food, furniture and more. Works best with clear photos of single objects.

## Author
Abhilasha Manjeet — [LinkedIn](https://linkedin.com/in/YOUR-LINKEDIN) | [HuggingFace](https://huggingface.co/AbhilashaManjeet)
