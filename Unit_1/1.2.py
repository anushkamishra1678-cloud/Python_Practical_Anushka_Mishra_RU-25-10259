
# Name: Anushka Mishra
# ERP ID: RU-25-10259
# Unit: 1
# Question Number: 1.2

import string

text = input("Enter a paragraph: ")
words = text.split()
sentences = sum(text.count(x) for x in ".!?")

print("\n--- TEXT REPORT ---")
print("Word Count:", len(words))
print("Sentence Count:", sentences)

upper = sum(c.isupper() for c in text)
lower = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = sum(c.isspace() for c in text)
special = sum(not c.isalnum() and not c.isspace() for c in text)

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

palindrome = []
for word in words:
    clean = word.strip(string.punctuation).lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindrome.append(clean)

print("Palindrome Words:", palindrome)

reversed_words = [word[::-1] for word in words]
print("Reversed Words:", reversed_words)

contact = input("\nEnter email or phone number: ")

if "@" in contact:
    name, domain = contact.split("@", 1)
    masked = name[:2] + "*" * max(0, len(name)-2)
    preview = masked + "@" + domain
else:
    preview = "*" * max(0, len(contact)-4) + contact[-4:]

print("Masked Preview:", preview)

password = input("\nEnter candidate password: ")
score = 0

if len(password) >= 10:
    print("1. Length: Passed")
    score += 1
else:
    print("1. Length: Failed")

if any(c.isupper() for c in password) and any(c.islower() for c in password):
    print("2. Mixed Case: Passed")
    score += 1
else:
    print("2. Mixed Case: Failed")

if any(c.isdigit() for c in password):
    print("3. Digit: Passed")
    score += 1
else:
    print("3. Digit: Failed")

if any(c in string.punctuation for c in password):
    print("4. Symbol: Passed")
    score += 1
else:
    print("4. Symbol: Failed")

if not any(c.isspace() for c in password):
    print("5. No Spaces: Passed")
    score += 1
else:
    print("5. No Spaces: Failed")

print("\nPassword Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Moderate Password")
else:
    print("Weak Password")
