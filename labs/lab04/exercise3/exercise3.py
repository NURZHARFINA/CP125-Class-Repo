# Lab 04 Exercise 3: Tanks to Refill
def get_tanks_to_refill(tank_levels,capacity):
    refill_indices=[]
    limit = capacity / 4

    for i in range(len(tank_levels)):
        if tank_levels[i] < limit :
            refill_indices.append(i)

    return refill_indices