# Lab 04 Exercise 1: Above the Class Average
def count_above_average(marks):
    if len(marks) == 0:
            return 0
    above_average = []
    average = sum(marks)/len(marks)
    for item in marks:
        if item > average:
            above_average.append(item)
    return len(above_average)