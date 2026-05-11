# 🚀 Sortify — AI Image Organizer

![Status](https://img.shields.io/badge/status-working-green?style=for-the-badge)

Sortify is a Python-based AI tool that automatically classifies and organizes images into categories like Food, Tech, and Animals using deep learning.

It uses a pretrained MobileNetV2 model to analyze images and sort them into structured folders.

---

## ✨ Features

* 🧠 Image classification using deep learning
* 📂 Automatic folder organization
* ⚡ Lightweight and CPU-friendly
* 🔍 Uses top-3 predictions for better accuracy
* 🛠️ Rule-based category mapping

---

## 🧠 Tech Stack

* Python
* TensorFlow / Keras
* NumPy
* PIL (Pillow)

---

## 📁 Project Structure

```
sortify/
├── main.py           # Core logic
├── input_images/     # Place images here (ignored in git)
├── output/           # Sorted images (ignored in git)
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```
git clone https://github.com/njansanjay/SortifyAI-Image-Classifier.git
cd SortifyAI-Image-Classifier 
```

---

### 2️⃣ Install Dependencies

```
python -m pip install -r requirements.txt
```

---

### 3️⃣ Add Images

Place images inside:

```
input_images/
```

---

### 4️⃣ Run the Program

```
python main.py
```

---

## 🧪 Usage

* Add images to `input_images/`
* Run the script
* Images will be automatically sorted into:

```
output/
├── Food/
├── Tech/
├── Animals/
└── Others/
```

---

## 🧠 How It Works

1. Image is resized and preprocessed
2. MobileNetV2 predicts top-3 labels
3. Labels are matched with predefined categories
4. Image is moved to corresponding folder

---

## ⚠️ Limitations

* Accuracy depends on pretrained ImageNet model
* Some images may be misclassified
* Limited category set (rule-based)
* No GUI (CLI-based tool)

---

## 🚀 Future Improvements

* 🧠 Use CLIP for better classification
* 🎨 Add GUI (desktop/web interface)
* 📱 Android app version
* 📂 Custom user-defined categories
* ☁️ Cloud-based processing

---

## 📸 Example Output

```
dog.jpg → Animals
pizza.jpg → Food
laptop.jpg → Tech
```

---

## 🧑‍💻 Author

Sanjay.R

---

## 📄 License

This project is open-source and available under the MIT License.

