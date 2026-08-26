import cv2
import mediapipe as mp
import pyttsx3
import threading
import time
import random
import numpy as np

# Voice function (Alag thread mein chalega taaki camera lag na kare)
def speak(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('rate', 150) # Bolne ki speed
    # Try to set female voice for sci-fi feel if available (optional)
    if len(voices) > 1:
        engine.setProperty('voice', voices[1].id) 
    engine.say(text)
    engine.runAndWait()

# MediaPipe Setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Camera Setup
cap = cv2.VideoCapture(0)

# Variables for Animation
scan_progress = 0
access_granted = False
scan_line_y = 100
scan_direction = 5
color_cyan = (255, 255, 0)
color_green = (0, 255, 0)
color_red = (0, 0, 255)

print("System Ready. Waiting for hand scan...")

while True:
    ret, frame = cap.read()
    if not ret:
        break
        
    frame = cv2.flip(frame, 1)
    h, w, c = frame.shape
    
    # Darken the background slightly for sci-fi feel
    overlay = frame.copy()
    cv2.rectangle(overlay, (0, 0), (w, h), (10, 20, 10), -1)
    frame = cv2.addWeighted(overlay, 0.4, frame, 0.6, 0)
    
    # Bounding box for scanning area
    box_x1, box_y1 = w//2 - 150, h//2 - 200
    box_x2, box_y2 = w//2 + 150, h//2 + 200
    cv2.rectangle(frame, (box_x1, box_y1), (box_x2, box_y2), color_cyan, 2)
    
    # UI Text
    cv2.putText(frame, "BIOMETRIC SCANNER V2.0", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color_cyan, 2)
    
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)
    
    if result.multi_hand_landmarks and not access_granted:
        # Hand Detected - Start Scanning
        hand_landmarks = result.multi_hand_landmarks[0]
        
        # Draw cool neon connections on hand
        mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS,
                               mp_draw.DrawingSpec(color=(0, 255, 255), thickness=2, circle_radius=4),
                               mp_draw.DrawingSpec(color=(255, 255, 0), thickness=2, circle_radius=2))
        
        # Display random "Calculations" on points
        wrist_x = int(hand_landmarks.landmark[0].x * w)
        wrist_y = int(hand_landmarks.landmark[0].y * h)
        random_hex = hex(random.randint(10000, 99999))
        cv2.putText(frame, f"DATA: {random_hex}", (wrist_x + 20, wrist_y), cv2.FONT_HERSHEY_PLAIN, 1, color_cyan, 1)
        
        # Increase scan progress
        scan_progress += 2
        
        # Moving Scanner Line Animation
        scan_line_y += scan_direction
        if scan_line_y > box_y2 - 10 or scan_line_y < box_y1 + 10:
            scan_direction *= -1
        cv2.line(frame, (box_x1, scan_line_y), (box_x2, scan_line_y), color_red, 3)
        
        # Status Text
        cv2.putText(frame, "ANALYZING HAND GEOMETRY...", (box_x1, box_y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_cyan, 2)
        
        if scan_progress >= 100:
            scan_progress = 100
            access_granted = True
            # Start voice in background
            threading.Thread(target=speak, args=("Biometric signature verified. Access Granted.",)).start()
            
    elif not access_granted:
        # No hand detected, reset scanner
        scan_progress = max(0, scan_progress - 5) # Dheere dheere progress kam hoga
        cv2.putText(frame, "ALIGN HAND IN FRAME", (box_x1 + 20, box_y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_red, 2)
    
    # Draw Progress Bar
    bar_width = 300
    bar_height = 20
    bar_x = w//2 - 150
    bar_y = h - 50
    
    # Progress bar border
    cv2.rectangle(frame, (bar_x, bar_y), (bar_x + bar_width, bar_y + bar_height), (255, 255, 255), 2)
    # Fill progress
    cv2.rectangle(frame, (bar_x, bar_y), (bar_x + int(bar_width * (scan_progress/100)), bar_y + bar_height), color_green, -1)
    
    cv2.putText(frame, f"SCAN: {scan_progress}%", (bar_x + 100, bar_y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_green, 2)
    
    # Access Granted State
    if access_granted:
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, h), (0, 50, 0), -1) # Green tint screen
        frame = cv2.addWeighted(overlay, 0.3, frame, 0.7, 0)
        
        cv2.putText(frame, "ACCESS GRANTED", (w//2 - 200, h//2), cv2.FONT_HERSHEY_SIMPLEX, 1.5, color_green, 4)
        cv2.putText(frame, "Welcome to the Mainframe.", (w//2 - 180, h//2 + 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color_green, 2)
        cv2.putText(frame, "Press 'r' to reset | 'ESC' to exit", (w//2 - 160, h - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)

    cv2.imshow("Security Scanner", frame)
    
    key = cv2.waitKey(1) & 0xFF
    if key == 27: # ESC
        break
    if key == ord('r'): # Reset everything manually
        access_granted = False
        scan_progress = 0

cap.release()
cv2.destroyAllWindows()