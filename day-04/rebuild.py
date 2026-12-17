nums = [9,8,10]
smallest = nums[0]

for num in nums:
    if num < smallest:
        smallest = num

print(f"Smallest: {smallest}")