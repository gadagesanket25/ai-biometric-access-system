# ai-biometric-access-system
A futuristic computer vision project that simulates a biometric security scanner. It tracks hand landmarks in real time using MediaPipe, renders a sci-fi HUD with dynamic scanning lasers and progress animations via OpenCV, and triggers automated audio verification using pyttsx3.  

OUTPUT:-

<img width="1080" height="594" alt="WhatsApp Image 2026-08-26 at 20 21 42" src="https://github.com/user-attachments/assets/186af56a-8e91-4e5f-b53d-3ffa631bb187" />


1. Project Details
Repository Name: ai-biometric-access-system

File Structure:
├── light.py
├── requirements.txt
└── README.md

2. requirements.txt
opencv-python
mediapipe
pyttsx3
numpy

3. README.md
# 🖐️ Biometric Hand Scanner (Sci-Fi UI)

A real-time hand-tracking security simulation built using **OpenCV**, **MediaPipe**, and **pyttsx3** featuring dynamic animations and voice feedback.


## 🚀 Features
- **Real-Time Hand Tracking:** Powered by MediaPipe Hands.
- **Sci-Fi HUD:** Includes dynamic scan lines, animated progress bars, and simulated data readouts.
- **Multithreaded Voice Feedback:** Seamless text-to-speech without camera lag[cite: 1].

## ⚙️ Setup & Run

Run the application:
python light.py


🎮 Controls
Place Hand in Box: Automatically begins scanning[cite: 1]

R: Reset scanner state[cite: 1]

ESC: Exit application[cite: 1]


**4. GitHub Upload Terminal Commands**
```bash
git init
git add .
git commit -m "Initial commit: Sci-Fi Hand Scanner"
git branch -M main
git remote add origin https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git
git push -u origin main



1. Install dependencies:
   ```bash
   pip install -r requirements.txt


