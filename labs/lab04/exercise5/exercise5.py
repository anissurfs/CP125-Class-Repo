# Lab 04 Exercise 5: Unique Visitors
def count_unique_visitors(saturday, sunday):
    total = saturday + sunday
    unique_visitors = []
    for item in total:
        if item not in unique_visitors:
            unique_visitors.append(item)
    return len(unique_visitors)