class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        seen = {}
        result = []
        for i in nums:
            if i not in seen:
                seen[i] = 1
            else:
                seen[i] +=1
        
        result = sorted(seen, key=seen.get, reverse=True)[:k]

        return result
