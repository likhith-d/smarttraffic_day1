import os
import cv2 as videoReader

video = videoReader.VideoCapture("samplevideo.mp4")
os.makedirs("extracted frames", exist_ok=True)
frames = 0
a = True
while a == True:
    a,b = video.read()
    if a == True:
        frames += 1
        if frames%25 == 1:
            videoReader.imwrite(f"extracted frames/frame_{frames}.png",b)
            print(f"Saved Frame #{frames}")
video.release()
print ("Total number of frames in the video is ", frames)

