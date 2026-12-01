def log_reading(func):
    def wrapper(temperature):
        print("Checking temperature:", temperature)
        return func(temperature)

    return wrapper


@log_reading
def is_hot(temperature):
    return temperature >= 80


print("Alert:", is_hot(85))