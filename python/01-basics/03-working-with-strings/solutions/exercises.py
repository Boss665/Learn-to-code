"""Lesson 03 mini practice solutions. Try them yourself first!"""

word = "Python"
first_letter = word[0]
last_letter = word[-1]
first_three = word[:3]
shouting = word.upper()
backwards = word[::-1]

messy = "   hello there   "
tidy = messy.strip()

sentence = "I like cats and cats like me"
dog_sentence = sentence.replace("cats", "dogs")
e_count = sentence.count("e")
has_like = "like" in sentence

price = 4.5
price_tag = f"Price: ${price:.2f}"
