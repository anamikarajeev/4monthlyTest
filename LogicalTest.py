sales = [1200, 800, 1200, 500, 950, 700]

highest = second_highest = None

for value in sales:
    if value == highest or value == second_highest:
        continue

    if highest is None or value > highest:
        second_highest = highest
        highest = value
    elif second_highest is None or value > second_highest:
        second_highest = value

if second_highest is None:
    raise ValueError("At least two unique sales values are required.")

print(second_highest)