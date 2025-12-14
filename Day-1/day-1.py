# ------------------------------
# Day 1: Python Basics Exercises
# ------------------------------

# 1️⃣ Count frequency of each character in a string
def char_frequency(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq

string_input = "python"
print("Character frequency:", char_frequency(string_input))


# 2️⃣ Merge two dictionaries by summing values of common keys
def merge_dicts_sum(d1, d2):
    result = d1.copy()
    for k, v in d2.items():
        if k in result:
            result[k] += v
        else:
            result[k] = v
    return result

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
print("Merged dictionary:", merge_dicts_sum(dict1, dict2))


# 3️⃣ Print only even numbers from a list 1–10
numbers = list(range(1, 11))
even_numbers = [num for num in numbers if num % 2 == 0]
print("Even numbers:", even_numbers)


# 4️⃣ Check if a number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

num = 17
print(f"Is {num} prime?:", is_prime(num))
