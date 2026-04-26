from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np
import os
import shutil

# Load model once
model = MobileNetV2(weights='imagenet')


def preprocess(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    x = image.img_to_array(img)
    x = np.expand_dims(x, axis=0)
    x = preprocess_input(x)
    return x


def predict(img_path):
    x = preprocess(img_path)
    preds = model.predict(x)
    decoded = decode_predictions(preds, top=3)[0]

    print(f"Predictions for {img_path}: {decoded}")  # ✅ now works

    return decoded


def map_label(preds):
    labels = [p[1] for p in preds]
    confidences = [p[2] for p in preds]

    print(f"All labels: {labels}")
    print(f"Confidences: {[round(c,2) for c in confidences]}")

    if max(confidences) < 0.05:
        return "Others"

    food_keywords = [
        'pizza','burger','cheeseburger','hotdog','sandwich',
        'cake','ice_cream','coffee','spaghetti','plate'
    ]

    tech_keywords = [
        'laptop','notebook','computer','keyboard','mouse','monitor'
    ]

    animal_keywords = [
        'dog','cat','retriever','hound','shepherd','puppy',
        'kitten','bird','eagle','parrot','horse','cow'
    ]

    def match(keywords):
        for label, conf in zip(labels, confidences):
            for k in keywords:
                if k in label and conf > 0.03:
                    return True
        return False

    if match(food_keywords):
        return "Food"

    if match(tech_keywords):
        return "Tech"

    if match(animal_keywords):
        return "Animals"

    return "Others"

    # 🔥 Check ALL top-3 labels
    def match(keywords):
        for label, conf in zip(labels, confidences):
            for k in keywords:
                if k in label and conf> 0.03:
                    return True
        return False

    if match(food_keywords):
        return "Food"

    if match(tech_keywords):
        return "Tech"

    if match(animal_keywords):
        return "Animals"

    return "Others"

    # 🔍 Match using substring (IMPORTANT upgrade)
    def match(keywords):
        return any(k in top_label for k in keywords)

    if match(food_keywords):
        return "Food"

    if match(tech_keywords):
        return "Tech"

    if match(animal_keywords):
        return "Animals"

    if match(person_keywords):
        return "People"

    return "Others"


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

            preds = predict(path)
            category = map_label(preds)

            print(f"{file} → {category}")

            if move:
                move_file(path, category)


if __name__ == "__main__":
    process_folder("input_images", move=True)