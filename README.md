# 👤 Face Recognition Login System (Django)

A biometric user authentication web application built using **Django**, **OpenCV**, and the **`face_recognition`** library. Instead of traditional passwords, users can register and log in by capturing their live face using an integrated webcam interface.

---

## ✨ Features

- **📸 Live WebCam Integration:** Uses HTML5 MediaDevices API (`getUserMedia`) and HTML5 Canvas to capture real-time facial snapshots from the browser.
- **🔒 Biometric Registration:** Converts captured live image snapshots from Base64 into JPEG media files, links them to a newly created Django user account, and saves them securely in the database.
- **🧠 Facial Embedding Verification:** Uses deep learning facial embeddings to extract 128-dimensional biometric vectors and compare live face captures against stored user face profiles.
- **⚡ Asynchronous API Endpoints:** Interacts seamlessly via JavaScript `fetch` calls, providing instant UI feedback without full page reloads.

---

## 🛠️ Tech Stack & Dependencies

- **Backend Framework:** Django 4.x (Python)
- **Computer Vision & AI:** `face_recognition` (dlib wrapper), `opencv-python`, `Pillow`, `numpy`
- **Frontend:** HTML5, CSS3, JavaScript (Canvas API, MediaDevices API)
- **Database:** SQLite (Django default)

---

## 🚀 Getting Started

### Prerequisites

Ensure you have **Python 3.8+** installed. *(Note: The `face_recognition` library requires CMake and C++ build tools installed on Windows to build `dlib`).*

bash
python --version

---

##💡 How It Works
1.Registration:
  *User inputs a username and grants webcam access.
  *Pressing "Capture Face" draws the current video frame to an HTML5 Canvas and exports a       Base64 data string.
  *The backend decodes the Base64 string into a JPEG file, creates a new Django user, and      saves the image file path under UserImages.
2.Login Verification:
  *The user enters their username and captures a new live image.
  *The backend retrieves the latest stored face image for that user.
  *Both images are converted into facial encodings using face_recognition.face_encodings().
  *The backend calls face_recognition.compare_faces() to check vector similarity. If a         biometric match is found, login is granted; otherwise, access is denied.

---

##👥 Contributors
Harsh Srivastava (Roll No: 2103420100044)
Harsh Pandey (Roll No: 2103420100043)
Institution: United College of Engineering and Research, Prayagraj

---

##🙏 Credits & Acknowledgments
Special thanks to the YouTube channel "Coding for All" for the technical guidance and video tutorials that helped build this project:
  *📺 Part 1 Tutorial: Django Face Login System – Part 1
  *📺 Part 2 Tutorial: Django Face Login System – Part 2

---

##📜 License
This project is open-source and intended for educational and research purposes.
