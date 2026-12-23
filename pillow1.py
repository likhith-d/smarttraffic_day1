from PIL import Image
import cv2

img = Image.open("CroppedFrames/edited1.png")
print(f"Size : {img.size} ; Mode : {img.mode}")
w, h = img.size
img = img.resize((int(w/2),int(h/2)),)
img.save("resized.png")
print(f"Size : {img.size} ; Mode : {img.mode}")
print(cv2.imread("resized.png").shape)