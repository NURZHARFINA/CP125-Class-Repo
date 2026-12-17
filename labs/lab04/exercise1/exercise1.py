# Lab 04 Exercise 1: Above the Class Average
def count_above_average(marks):
    if not marks:
        return 0

    average = sum(marks) / len(marks)
    return sum( 1 for mark in marks if mark > average)