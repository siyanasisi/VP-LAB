def count_vowels(string):
    vowels = "aeiouAEIOUаъоуеиюяАЕИОУЮЯ"
    count = 0
    for char in string:
        if char in vowels:
            count += 1
    return count


print(count_vowels("test test test"))
print(count_vowels("много гласни звуковеее"))