
def twoSum(nums, target):
    hashmap = {}

    for i, num in enumerate(nums):
        complement = target - num

        if complement in hashmap:
            return [hashmap[complement], i]

        hashmap[num] = i


# Example input
nums = [2, 7, 11, 15]
target = 9

# Function call
result = twoSum(nums, target)

print("Array:", nums)
print("Target:", target)
print("Output:", result)
