"""Larger practice solution: Shared hobbies."""

mine_text = input("Your hobbies: ")
theirs_text = input("Your friend's hobbies: ")

mine = set()
for hobby in mine_text.split(","):
    hobby = hobby.strip().lower()
    if hobby:
        mine.add(hobby)

theirs = set()
for hobby in theirs_text.split(","):
    hobby = hobby.strip().lower()
    if hobby:
        theirs.add(hobby)

in_common = mine & theirs
only_me = mine - theirs
only_friend = theirs - mine
everything = mine | theirs

if in_common:
    print(f"In common: {', '.join(sorted(in_common))}")
else:
    print("In common: none")

if only_me:
    print(f"Only you: {', '.join(sorted(only_me))}")
else:
    print("Only you: none")

if only_friend:
    print(f"Only your friend: {', '.join(sorted(only_friend))}")
else:
    print("Only your friend: none")

if everything:
    print(f"All hobbies: {', '.join(sorted(everything))}")
else:
    print("All hobbies: none")
