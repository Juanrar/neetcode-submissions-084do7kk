class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = {}
        for s in strs:
            anagram = ''.join(sorted(s))
            if anagram in count:
                count[anagram].append(s)
            else:
                count[anagram] = [s]
        return (list(count.values()))
