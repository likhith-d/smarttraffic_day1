import cv2 as videoReader

video = videoReader.VideoCapture("samplevideo.mp4")
frames = 0
a = True
while a == True:
    a,b = video.read()
    if a == True:
        frames += 1
video.release()
print ("Total number of frames in the video is ", frames)