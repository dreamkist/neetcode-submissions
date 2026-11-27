class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cout = Counter(nums)
        sortlist = sorted(cout,key= cout.get,reverse=True)
        return (sortlist[:k])
