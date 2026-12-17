# Lab 04 Exercise 5: Unique Visitors
def count_unique_visitors(saturday_visitors,sunday_visitors):
    unique_names=[]

    for name in saturday_visitors:
        if name not in unique_names:
            unique_names.append(name)

    for name in sunday_visitors:
        if name not in unique_names:
            unique_names.append(name)

    return len(unique_names)
    
