# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations,name):
    if name in stations:
        return stations.index(name)
    else:
        return -1

def count_stops(stations,start,end):
    pos1 = find_station(stations,start)
    pos2 = find_station(stations,end)

    if pos1 == -1 or pos2 == -1:
        return -1

    
    return abs(pos2 - pos1)

