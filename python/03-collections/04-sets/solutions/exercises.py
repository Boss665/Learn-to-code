"""Unit 3, Lesson 04 mini practice solutions. Try them yourself first!"""

numbers = [3, 1, 3, 2, 1, 3]
unique_numbers = set(numbers)
different_count = len(set(numbers))

word = "mississippi"
letters = set(word)

team_a = {"Ana", "Ben", "Cy"}
team_b = {"Cy", "Dee", "Ana"}
in_both = team_a & team_b
everyone = team_a | team_b
only_a = team_a - team_b
just_one = team_a ^ team_b

empty = set()

tags = {"python", "code"}
tags.add("fun")
tags.discard("code")

team_a_text = ", ".join(sorted(team_a))
