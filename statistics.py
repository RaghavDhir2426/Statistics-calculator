# List Statistics Calculator - Menu Driven Version

from collections import Counter
import math

# Function definitions
def mean(nums):
    return sum(nums) / len(nums)

def median(nums):
    nums.sort()
    n = len(nums)
    if n % 2 == 0:
        return (nums[n//2 - 1] + nums[n//2]) / 2
    else:
        return nums[n//2]

def mode(nums):
    count = Counter(nums)
    max_freq = max(count.values())
    return [k for k, v in count.items() if v == max_freq]

def std_deviation(nums):
    avg = mean(nums)
    variance = sum((x - avg) ** 2 for x in nums) / len(nums)
    return math.sqrt(variance)

# Input list
numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))

while True:
    print("\n=== List Statistics Calculator ===")
    print("1. Mean")
    print("2. Median")
    print("3. Mode")
    print("4. Maximum & Minimum")
    print("5. Range")
    print("6. Standard Deviation")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == '1':
        print(f"Mean: {mean(numbers)}")
    elif choice == '2':
        print(f"Median: {median(numbers.copy())}")
    elif choice == '3':
        print(f"Mode: {mode(numbers)}")
    elif choice == '4':
        print(f"Maximum: {max(numbers)}, Minimum: {min(numbers)}")
    elif choice == '5':
        print(f"Range: {max(numbers) - min(numbers)}")
    elif choice == '6':
        print(f"Standard Deviation: {std_deviation(numbers):.2f}")
    elif choice == '7':
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
