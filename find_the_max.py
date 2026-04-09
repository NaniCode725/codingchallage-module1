def find_max (numbers):
    return max(numbers)
print (find_max([3, 7, 9, 21, 15]))

#loop
def find_max(numbers): 
    current_max = numbers[0]
    for num in numbers:
        if num > current_max:
            
            current_max = num
            return current_max
        print(find_max([3, 7, 9, 21, 15]))

