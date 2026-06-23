# Data
full_name = "Alozie Glory"
mother_name = "Alozie Jovita"
street = "MCC Street"

# Combine everything into one string
text = full_name + mother_name + street

# Remove spaces and make lowercase (for consistency)
text = text.replace(" ", "").lower()

# 1. Total characters (no spaces)
total_chars = len(text)
print("Total characters:", total_chars)

# 2. Unique letters
unique_letters = set(text)
print("Unique letters:", unique_letters)

# 3. Vowel percentage
vowels = "aeiou"
vowel_count = 0

for char in text:
    if char in vowels:
        vowel_count += 1

vowel_percentage = (vowel_count / total_chars) * 100
print("Vowel percentage:", round(vowel_percentage, 2), "%")

# 4. Most repeated letter
frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

most_repeated = max(frequency, key=frequency.get)
print("Most repeated letter:", most_repeated)

# 5. Check if all 5 vowels are present
all_vowels_present = set(vowels).issubset(set(text))
print("Contains all vowels:", all_vowels_present)