import math
def time_to_minutes (hour, minute):
    minutes_parked = hour * 60 + minute
    return minutes_parked



def calculate_parking_fee (minutes_parked):
    if minutes_parked <= 15:
        fee = 0
    else:
        extra_hours = math.ceil((minutes_parked - 60) / 60)
        fee = 3 + extra_hours * 2
        if fee > 20:
            fee = 20
    return fee