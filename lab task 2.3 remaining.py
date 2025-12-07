# Program: To Display All Prime Numbers in a Given Range and Print Their Sum

def is_prime(num):
    """Check if a number is prime"""
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

def prime_in_range(start, end):
    """Return list of prime numbers in a given range"""
    primes = []
    for n in range(start, end + 1):
        if is_prime(n):
            primes.append(n)
    return primes

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

primes = prime_in_range(start, end)
print("Prime numbers in this range are:", primes)
print("Sum of prime numbers is:", sum(primes)