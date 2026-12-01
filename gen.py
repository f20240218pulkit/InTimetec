def hot_readings(temperatures):
    for temperature in temperatures:
        if temperature >= 80:
            yield temperature


readings = [72, 85, 78, 91, 80]
alerts = hot_readings(readings)

print("First alert:", next(alerts))

for temperature in alerts:
    print("Next alert:", temperature)