def reverse_string(name):
    if len(name) == 0:
        return name
    else:
        return reverse_string(name[1:]) + name[0]
print(reverse_string("Jacky"))

def find_biggest(numbers):
    biggest = numbers[0]
    for num in numbers:
        if num > biggest:
            biggest = num
    return biggest

my_list = [3, 4, 7, 6, 90]
print(find_biggest(my_list))

def count_vowels(name):
    vowels = "aueiouAEIOU"
    count = 0
    for word in name:
        for char in word:
            if char in vowels:
                count += 1
            
    return count
my_names = ["apple","banana"]
print(count_vowels(my_names))

def remove_duplicates(my_dupli):
    seen = set()
    result = []
    for item in my_dupli:
        if item not in seen:
            result.append(item)
            seen.add(item)
    return result

def sum_of_only_even(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total += num
    return total

numbers = [3,5,6,7,8]
print(sum_of_only_even(numbers))