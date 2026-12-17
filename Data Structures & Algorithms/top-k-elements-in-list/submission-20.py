class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for n in nums:
            count[n] = 1 + count.get(n, 0)
        
        result = []
        for _ in range(k):
            maxKey = -1000000000
            for key in count.keys():
                if maxKey == -1000000000 or count[maxKey] < count[key]:
                    maxKey = key
            result.append(maxKey)
            print(maxKey)
            del count[maxKey] 
        
        return result