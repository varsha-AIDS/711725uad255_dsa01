def two_sum(nums, target):
    # Return [i, j] with nums[i] + nums[j] == target and i < j.
  seen={}
  for i in range(len(nums)):
        needed = target - nums[i]

        if needed in seen:
            return [seen[needed], i]

        seen[nums[i]] = i

    
  
  return []


print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
