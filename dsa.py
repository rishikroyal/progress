class Solution:
    def twoSum(nums, target):
        for i in nums:
            if target - i in nums:
                if target - i == i:
                    if nums.count(i) > 1:
                        first_idx = nums.index(i)
                        second_idx = nums.index(i, first_idx + 1)
                        return [first_idx, second_idx]
                else:
                    return [nums.index(i), nums.index(target - i)]
    nums = [2,7,11,15]
    target = 9
    print(twoSum(nums,target))