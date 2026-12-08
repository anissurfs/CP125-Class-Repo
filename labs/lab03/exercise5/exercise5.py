# Lab 03 Exercise 5: Race Overtake Detector
def find_position(checkpoint, car_num):
    for i in range (len(checkpoint)):
        if car_num == checkpoint[i]:
            return i

def did_overtake(checkpoint1, checkpoint2, car_num1, car_num2):
    if find_position(checkpoint1, car_num1) > find_position(checkpoint1, car_num2):
        if find_position(checkpoint2, car_num1) < find_position(checkpoint2, car_num2):
            return True
        else:
            return False
    else:
        if find_position(checkpoint1, car_num1) > find_position(checkpoint1, car_num2):
            return True
        else:
            return False