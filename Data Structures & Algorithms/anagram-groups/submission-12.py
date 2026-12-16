class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for s in strs:
            anagram = ''.join(sorted(s))
            if anagram in groups:
                groups[anagram].append(s)
            else:    
                groups[anagram] = [s]
        return list(groups.values())