class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        result = []
        for i in range(0, n-1):
            for j in range (i, n):
                if nums[i] + nums[j] == target and i != j:
                    result.append(i)
                    result.append(j)
            
        return result
