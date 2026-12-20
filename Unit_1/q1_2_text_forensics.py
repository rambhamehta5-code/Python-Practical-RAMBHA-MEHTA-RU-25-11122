# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 1
# Question Number: Q1.2 - Text Forensics & Password Policy Auditor

import re

def analyze_text(paragraph):
    words = paragraph.split()
    sentences = [s for s in re.split(r'[.!?]+', paragraph) if s.strip()]
    upper = sum(1 for c in paragraph if c.isupper())
    lower = sum(1 for c in paragraph if c.islower())
    digits = sum(1 for c in paragraph if c.isdigit())
    spaces = sum(1 for c in paragraph if c.isspace())
    special = len(paragraph) - (upper + lower + digits + spaces)

    palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in words]

    masked = re.sub(r'[\w\.-]+@[\w\.-]+', lambda m: m.group(0)[0] + "***@" + m.group(0).split("@")[1], paragraph)
    masked = re.sub(r'\b\d{10}\b', lambda m: m.group(0)[:2] + "******" + m.group(0)[-2:], masked)

    print("\n--- Text Forensics Report ---")
    print(f"Words: {len(words)}, Sentences: {len(sentences)}")
    print(f"Uppercase: {upper}, Lowercase: {lower}, Digits: {digits}, Spaces: {spaces}, Special: {special}")
    print(f"Palindrome Words: {palindromes}")
    print(f"Reversed Words: {' '.join(reversed_words)}")
    print(f"Masked Preview: {masked}")

def audit_password(password):
    rules = {
        "Length >= 10": len(password) >= 10,
        "Mixed Case (Upper & Lower)": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains Digit": any(c.isdigit() for c in password),
        "Contains Symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "No Spaces": not any(c.isspace() for c in password)
    }
    score = sum(rules.values())
    print("\n--- Password Policy Audit ---")
    for rule, passed in rules.items():
        print(f"{rule}: {'PASS' if passed else 'FAIL'}")
    print(f"Strength Score: {score}/5")

if __name__ == "__main__":
    para = input("Enter a paragraph: ")
    pwd = input("Enter a candidate password: ")
    analyze_text(para)
    audit_password(pwd)
