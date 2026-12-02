"""Larger practice solution: Username generator."""

first = input("First name: ").strip()
last = input("Last name: ").strip()
year = input("Year of birth: ").strip()

full_name = f"{first} {last}".title()
initials = f"{first[0]}.{last[0]}.".upper()
username = (first[:3] + last + year[-2:]).lower()
letters = len(first) + len(last)

print(f"Full name: {full_name}")
print(f"Initials: {initials}")
print(f"Username: {username}")
print(f"Your name has {letters} letters.")
