# Contact list with duplicates
contacts = [
    "Dickson", "dickson ", "Valentine", "VALENTINE", "John",
    " john", "Grace", "grace ", "Peter", "PETER",
    "David", "Sarah", "Emeka", "Chinedu", "Esther"
]

cleaned = []

# Clean names
for name in contacts:
    cleaned.append(name.strip().lower())

# Find duplicates
duplicates = set()

for name in cleaned:
    if cleaned.count(name) > 1:
        duplicates.add(name)

# Print results
print("Cleaned Contact List:")
print(cleaned)

print("\nDuplicates:")
print(duplicates)