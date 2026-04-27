import os
import shutil
import torch
import clip
from PIL import Image

# 🔹 Setup CLIP
device = "cpu"
model, preprocess_clip = clip.load("ViT-B/32", device=device)

# 🔹 Define categories (you can edit these anytime)
# DEFAULT (fallback)
categories = ["food", "animal", "technology", "person", "vehicle", "nature"]

def set_categories(new_categories):
    global categories, text_tokens
    categories = new_categories
    text_tokens = clip.tokenize(categories).to(device)

text_tokens = clip.tokenize(categories).to(device)

def predict_clip(img_path):
    image = preprocess_clip(Image.open(img_path)).unsqueeze(0).to(device)

    with torch.no_grad():
        logits_per_image, _ = model(image, text_tokens)
        probs = logits_per_image.softmax(dim=-1).cpu().numpy()[0]

    best_idx = probs.argmax()
    return categories[best_idx], probs[best_idx]


def move_file(img_path, category):
    dest_folder = f"output/{category}"
    os.makedirs(dest_folder, exist_ok=True)

    filename = os.path.basename(img_path)
    dest_path = os.path.join(dest_folder, filename)

    # prevent overwrite
    if os.path.exists(dest_path):
        base, ext = os.path.splitext(filename)
        dest_path = os.path.join(dest_folder, f"{base}_copy{ext}")

    shutil.move(img_path, dest_path)


def process_folder(folder, move=True):
    for file in os.listdir(folder):
        if file.lower().endswith(('.jpg', '.png', '.jpeg')):
            path = os.path.join(folder, file)

            label, conf = predict_clip(path)

            print(f"{file} → {label} ({conf:.2f})")

            if move:
                move_file(path, label.capitalize())


if __name__ == "__main__":
    process_folder("input_images", move=True)