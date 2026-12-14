class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        aux = {}
        for i in range(len(nums)):
            search = target - nums[i]
            if search in aux:
                return [aux[search], i]
            aux[nums[i]] = i
        return []