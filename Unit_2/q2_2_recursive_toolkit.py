# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 2
# Question Number: Q2.2 - Functional Data Pipeline & Recursive Toolkit

total_operations = 0

def track_operation():
    global total_operations
    total_operations += 1

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(lst):
    if not lst:
        return 0
    return lst[0] + recursive_sum(lst[1:])

def binary_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)

def data_pipeline(numbers, discount_pct=10):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount_pct / 100), 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared

def main():
    while True:
        print("\n--- Functional Data Pipeline & Recursive Toolkit ---")
        print("1. Factorial & Fibonacci (Recursive)")
        print("2. Recursive List Sum & Binary Search")
        print("3. Data Transformation Pipeline (lambda/filter/map)")
        print("4. Show Total Operations (Global Scope)")
        print("5. Exit")

        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            n = int(input("Enter a non-negative integer: "))
            print(f"Factorial({n}) = {factorial(n)}")
            print(f"Fibonacci sequence: {[fibonacci(i) for i in range(n)]}")
            track_operation()
        elif choice == "2":
            arr = sorted(list(map(int, input("Enter numbers separated by spaces: ").split())))
            target = int(input("Enter number to search: "))
            print(f"Sorted List: {arr}")
            print(f"Recursive Sum: {recursive_sum(arr)}")
            idx = binary_search(arr, target)
            print(f"Binary Search Index: {idx}")
            track_operation()
        elif choice == "3":
            nums = list(map(int, input("Enter numbers (can include negatives) separated by spaces: ").split()))
            disc = float(input("Enter discount % (default 10): ") or 10)
            cleaned, evens, discounted, squared = data_pipeline(nums, discount_pct=disc)
            print(f"Cleaned (>=0): {cleaned}")
            print(f"Evens: {evens}")
            print(f"Discounted ({disc}%): {discounted}")
            print(f"Squared Evens: {squared}")
            track_operation()
        elif choice == "4":
            print(f"Total operations executed: {total_operations}")
        elif choice == "5":
            print(f"Exiting. Total operations executed: {total_operations}")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
