"""Unit 2, Lesson 01 mini practices.

Replace each `None` with your answer. Run `python check.py` to check.
Most answers need an if statement: delete the `= None` line and write an
if statement in its place that sets the variable in each branch, like this:

    if some_condition:
        answer = "this"
    else:
        answer = "that"

Don't change the values you are given. Use them in your conditions.
"""

# 1. If temperature is above 25, set weather to "hot".
#    Otherwise, set weather to "not hot".
temperature = 31
weather = None

# 2. Set parity to "even" if number is even, or "odd" if it is odd.
#    (Hint: a number is even when number % 2 == 0.)
number = 7
parity = None

# 3. Set grade using these rules:
#    90 or more -> "A",  80 or more -> "B",  70 or more -> "C",  anything else -> "F"
score = 74
grade = None

# 4. If password is exactly "open sesame", set message to "Welcome!".
#    Otherwise, set message to "Access denied."
password = "open sesame"
message = None

# 5. The user typed answer. Clean it up with .strip() and .lower(), then
#    set said_yes to True if the cleaned answer is "yes", or False if not.
answer = "  YES "
said_yes = None

# 6. If balance is enough to pay price, set result to "Bought it!".
#    Otherwise, use an f-string to say how much more is needed, like:
#    "Need $15 more."   (let Python work out the 15)
balance = 20
price = 35
result = None

# 7. Fix the bug! size should be "large" for a height of 120, but this code
#    sets it to "medium". Rearrange the branches so it works.
height = 120
if height > 50:
    size = "medium"
elif height > 100:
    size = "large"
else:
    size = "small"

# 8. Set article to "an" if word starts with a vowel (a, e, i, o or u),
#    or "a" if it doesn't. Then use an f-string to set phrase to the article
#    and the word with a space between, like "an apple".
word = "apple"
article = None
phrase = None
