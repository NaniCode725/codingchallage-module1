def is_prime(numbers):
    if numbers <= 1:
        return False
    for i in range(2, numbers):
        if numbers % i ==0:
            return False
    return True

print (is_prime(12))
print (is_prime(3))