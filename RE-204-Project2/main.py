import os
os.environ["OPENCV_VIDEOIO_MSMF_ENABLE_HW_TRANSFORMS"] = "0"

#^^ dont forget to remove this when moving to the pi ^^^
import cv2
import easyocr

reader = easyocr.Reader(['en'])
cam = cv2.VideoCapture(1)

while True:
    
    if not cam.isOpened():
        print("Webcam is not detected")
        status = False
    else:
        print("Webcam is seen!")
        status = True

    ret, frame = cam.read()

    if not ret or frame is None:
        print("Error no frames or ret")
    else:
        # [146:242,212:392]
        roigen = frame
        roigen = cv2.cvtColor(roigen,cv2.COLOR_BGR2GRAY)
    
    digitResult = reader.readtext(roigen, detail=0,allowlist='0123456789+')
    s = digitResult[0]

    digit1 = int(s[0])
    digit2 = int(s[2])
    print(digit1)
    print(digit2)
    print(digit1+digit2)
    input("Press Enter when finished")

    




