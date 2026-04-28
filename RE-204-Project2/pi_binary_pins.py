import RPi.GPIO as GPIO

#GPIO 14 (8)-> input 1
#GPIO 15 (10)-> input 2
#GPIO 18 (12)-> input 3
#GPIO 23 (16)-> input 4
#GPIO 24 (18)-> reader

pinArray = [8,10,12,16,16]

def setup():
    GPIO.setmode(8,GPIO.OUT)    
    GPIO.setmode(10,GPIO.OUT)
    GPIO.setmode(12,GPIO.OUT)
    GPIO.setmode(16,GPIO.OUT)
    GPIO.setmode(18, GPIO.IN)
    reset()

def waitState():
    status = True
    print("Waiting for state to be free")
    while status:
        if GPIO.input(18) == True:
            status = False
    print("Program is now free")


def reset():
    for i in pinArray:
        GPIO.output(i,0)

def bit2pin(num):
    if num < 10:
        bit = bin(num)[2:]
        bitArray = list(map(int, str(bit)))
        for i in range(len(bitArray)):
            GPIO.output(pinArray[i],bitArray[i])
    else:
        numArray = list(map(int, str(num)))

        for i in numArray:
            bit = bin(i)[2:]
            bitArray = list(map(int, str(bit)))
            for i in range(len(bitArray)):
                GPIO.output(pinArray[i],bitArray[i])
            waitState()









