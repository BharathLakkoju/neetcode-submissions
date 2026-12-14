class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counted = Counter(nums)
        return sorted(counted, key=counted.get, reverse=True)[:k]
