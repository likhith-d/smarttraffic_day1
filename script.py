import cv2 as videoReader

video = videoReader.VideoCapture("samplevideo.mp4")
value1,value2 = video.read()
if value1 == True:
    print ("Type of Value2 is ", type(value2))
    print ("Shape of Value2 is ", value2.shape)
video.release()