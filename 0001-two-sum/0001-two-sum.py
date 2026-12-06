class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = dict()
        for i in range(len(nums)):
            key = target - nums[i]
            if key in seen:
                return [seen[key], i]
            else:
                seen[nums[i]] = i
        return [-1, -1]
        