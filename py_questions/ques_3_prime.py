#Develope code, which prints all Prime Numbers between 0 to 10, using list comprehension.
def is_prime(number):
    if number < 2:
        return False

    for divisor in range(2, number):
        if number % divisor == 0:
            return False

    return True


primes = [number for number in range(11) if is_prime(number)]
print(primes)