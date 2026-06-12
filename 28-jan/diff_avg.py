# Given a list of numbers,first calculate the average of all the numbers.Then, create and print a new list where each element is the difference between the original number and the calculated average.
# Sample Input: [10, 20, 30]
# Expected Output: [-10.0, 0.0, 10.0]
# # (The average is 20.0. Calculated as: 10-20, 20-20, 30-20)

def difference_from_average(numbers):
    total = 0
    count = 0

    # Calculate sum and count
    for num in numbers:
        total += num
        count += 1

    average = total / count

    # Create new list with differences
    result = []
    for num in numbers:
        result.append(num - average)

    print(result)


# Sample Input
difference_from_average([10, 20, 30, 89,83])
