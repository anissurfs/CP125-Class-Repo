# Lab 04 Exercise 3: Tanks to Refill
def get_tanks_to_refill(tanks_level, capacity):
    tanks_to_refill = []
    quarter = capacity * 0.25
    for i in range (len(tanks_level)):
        if tanks_level[i] < quarter:
            tanks_to_refill.append(i)
    return tanks_to_refill