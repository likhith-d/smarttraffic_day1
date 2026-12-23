import cv2
import os

os.makedirs("CroppedFrames", exist_ok=True)
a = 1
while a <= 1176:
    img = cv2.imread(f"extracted frames/frame_{a}.png")
    img = img[0:687, 98:1279]
    print(f"Cropped Frame{a}")
    cv2.imwrite(f"CroppedFrames/edited{a}.png",img)
    print(f"Saved Frame{a}")
    a+=25
print("Done")