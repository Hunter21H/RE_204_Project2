import pi_binary_pins as pbp

pbp.setup()

while True:
    num = input("Input a number that is between 0 & 9")
    print("Number is: ", num)
    pbp.bit2pin(num)
    pbp.waitState()