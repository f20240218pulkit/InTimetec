"""Which machine warmed up most? Is it also the hottest at the end?

Rows are machines, columns are start, middle and end temperatures in °C. Temperature rise could be an input to an energy forecast.
"""

names = ["A", "B", "C"]
temperatures = [[85, 88, 90], [55, 65, 77], [60, 62, 69]]
rises = []
for i, readings in enumerate(temperatures):
    # enumerate gives both the row number and the row itself.
    rise = readings[-1] - readings[0]
    rises.append(rise)
    print(names[i], "ended at", readings[-1], "and rose by", rise)
winner = rises.index(max(rises))
print("Largest rise:", names[winner])

# Expected: A ends hottest (90 °C), but B rises most (22 °C).
# Try it: Change B's last reading to 62. Predict the new winner before running.
