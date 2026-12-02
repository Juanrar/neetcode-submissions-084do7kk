class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        result = 0
        l = 0
        r = 0
        count = set()
        while l < len(s):
            while r < len(s):
                #print(count, result)
                if not s[r] in count:
                    result = max(result, r - l + 1)
                    count.add(s[r])
                    r += 1
                else:
                    break
            if s[l] in count:
                count.remove(s[l])
            l += 1
        return result