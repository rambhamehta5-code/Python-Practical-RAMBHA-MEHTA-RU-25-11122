# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 1
# Question Number: Q1.1 - Menu-Driven Number Theory & Pattern Suite

import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n

def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

def main():
    while True:
        print("\n--- Number Theory & Pattern Suite ---")
        print("1. Prime Factors & Prime Check")
        print("2. Armstrong & Palindrome Verification")
        print("3. GCD & LCM Calculation")
        print("4. Numeric Pyramid Pattern")
        print("5. Future Feature (Placeholder)")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            n = int(input("Enter a positive integer: "))
            print(f"Prime: {is_prime(n)}, Prime Factors: {prime_factors(n)}")
        elif choice == "2":
            n = int(input("Enter a non-negative integer: "))
            print(f"Armstrong: {is_armstrong(n)}, Palindrome: {is_palindrome(n)}")
        elif choice == "3":
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            gcd_val = math.gcd(a, b)
            lcm_val = abs(a * b) // gcd_val if gcd_val else 0
            print(f"GCD: {gcd_val}, LCM: {lcm_val}")
        elif choice == "4":
            rows = int(input("Enter number of rows: "))
            for i in range(1, rows + 1):
                print(" " * (rows - i), end="")
                for j in range(1, i + 1):
                    print(j, end=" ")
                print()
        elif choice == "5":
            pass
            print("Coming soon.")
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
            continue

if __name__ == "__main__":
    main()
