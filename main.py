import cv2
import mediapipe as mp





#open cam
videoCap = cv2.VideoCapture(0)

#read image
success, img = videoCap.read()

if success:
    cv2.imshow("CamOutput", img)
    cv2.waitKey(1)
