def analyze_numbers(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    positive_count = sum(1 for n in numbers if n > 0)
    return total, average, positive_count

numbers1 = [18, 2, -5, 0, 10, -3]
print("1:", analyze_numbers(numbers1))


def find_index(numbers, number):
    if number in numbers:
        return numbers.index(number)
    return -1

numbers2 = [18, 2, -5, 0, 10, -3]
num = int(input("Ədədi daxil edin: "))
print("2:", find_index(numbers2, num))


def split_even_odd(numbers):
    evens = []
    odds = []
    for n in numbers:
        if n % 2 == 0:
            evens.append(n)
        else:
            odds.append(n)
    return evens, odds

numbers3 = [18, 2, -5, 0, 10, -3, 55, 98, -23]
print("3:", split_even_odd(numbers3))



sentence = "Salam dünya, burada pythonla kod yazırıq. Dərsdə 2 uşaq var."


def is_palindrome(word):
    word = word.lower()
    return word == word[::-1]

word = "Entertainment"
print("5:", is_palindrome(word))
