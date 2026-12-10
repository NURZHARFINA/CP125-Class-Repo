# Lab 03 Exercise 4: Weather Trend Analyzer
def has_warming_trend(Temps):
    for i in range(len(Temps)-2):
        if Temps[i] < Temps[i+1] and Temps[i+1] < Temps[i+2]:
            return True

    return False 