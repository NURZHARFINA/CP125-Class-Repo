# Lab 03 Exercise 5: Race Overtake Detector
def find_position(checkpoint,car_number):
    return checkpoint.index(car_number)

def did_overtake(checkpoint1,checkpoint2,car1,car2):
    was_behind = find_position(checkpoint1,car1) 
    is_ahead = find_position(checkpoint1,car2) 

    was_behind2 = find_position(checkpoint2,car1)
    is_ahead2 = find_position(checkpoint2,car2)

    if was_behind > was_behind2 and is_ahead < is_ahead2:
        return True 
    else:
        return False