# Lab 03 Exercise 4: Weather Trend Analyzer
def has_warming_trend (daily_temp):
    if len(daily_temp) < 3:
        return False
    for i in range(len(daily_temp)):
        if i + 2 < len(daily_temp):
            if daily_temp[i] < daily_temp[i+1] and daily_temp[i+1] < daily_temp[i+2]:
                return True
    
    return False

