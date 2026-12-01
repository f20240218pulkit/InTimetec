readings = [101, 105]
cursor = iter(readings)

print(next(cursor))
print(next(cursor))
print(next(cursor, "Done")) 

def read_valid(readings):
    for reading in readings:
        if reading >= 0:
            yield reading


valid = read_valid([101, -5, 105])

print(next(valid))
print(next(valid))
print(next(valid, "Done"))

def read_valid(readings):
    for reading in readings:
        if reading >= 0:
            yield reading


valid = read_valid([101, -5, 0, 105])

print("First:", next(valid))

for reading in valid:
    print("Loop:", reading)

print("After loop:", next(valid, "Done"))