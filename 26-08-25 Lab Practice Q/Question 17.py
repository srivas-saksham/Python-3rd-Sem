# Question 17: Rotate a List by K positions

nums = [1, 2, 3, 4, 5]
k = 2

rotated = nums[-k:] + nums[:-k]
print(rotated)   # [4, 5, 1, 2, 3]
