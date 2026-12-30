"""Larger practice solution: Word counter."""

text = input("Enter some text: ").lower()

counts = {}
total = 0
for word in text.split():
    word = word.strip(".,!?")
    if word == "":
        continue
    counts[word] = counts.get(word, 0) + 1
    total += 1

print(f"Total words: {total}")
print(f"Unique words: {len(counts)}")

for word, count in counts.items():
    print(f"{word}: {count}")

most_common = ""
highest = 0
for word, count in counts.items():
    if count > highest:
        most_common = word
        highest = count

print(f"Most common: {most_common} ({highest} times)")
