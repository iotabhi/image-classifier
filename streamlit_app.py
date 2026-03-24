import streamlit as st
from PIL import Image
import torch
from torchvision import models, transforms
import json, urllib.request

@st.cache_resource
def load_model():
    model = models.resnet50(weights="DEFAULT")
    model.eval()
    return model

@st.cache_resource
def load_labels():
    url = "https://raw.githubusercontent.com/anishathalye/imagenet-simple-labels/master/imagenet-simple-labels.json"
    with urllib.request.urlopen(url) as f:
        return json.load(f)

def preprocess(image):
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225]
        )
    ])
    return transform(image).unsqueeze(0)

# --- Page config ---
st.set_page_config(page_title="Image Classifier", page_icon="🔍", layout="centered")

st.title("Image Classifier")
st.caption("Upload a photo — ResNet50 will identify what's in it.")
st.info("Works best with: dogs, cats, cars, birds, food, furniture. Sky/nature photos may give low confidence — that's normal for this model.")

uploaded = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, use_container_width=True)

    with st.spinner("Analysing image..."):
        model = load_model()
        labels = load_labels()

        with torch.no_grad():
            tensor = preprocess(image)
            output = model(tensor)
            probs = torch.nn.functional.softmax(output[0], dim=0)

    top5 = torch.topk(probs, 5)

    st.subheader("Results")

    top_label = labels[top5.indices[0].item()]
    top_score = round(top5.values[0].item() * 100, 1)

    if top_score >= 50:
        st.success(f"Best guess: **{top_label}** — {top_score}% confidence")
    elif top_score >= 25:
        st.warning(f"Best guess: **{top_label}** — {top_score}% confidence (low confidence)")
    else:
        st.error(f"Not sure! Best guess: **{top_label}** — {top_score}% confidence. Try a clearer photo of an animal, car or food.")

    st.write("Top 5 predictions:")
    for i in range(5):
        label = labels[top5.indices[i].item()]
        score = round(top5.values[i].item() * 100, 1)

        col1, col2 = st.columns([3, 1])
        with col1:
            st.progress(score / 100, text=label)
        with col2:
            st.metric(label="", value=f"{score}%")

    st.divider()
    st.caption("Model: ResNet50 trained on ImageNet (1000 categories)")