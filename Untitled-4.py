def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([16, 56, 23, 89, 4])
print(f"The minimum is {low} and the maximum is {high}.")