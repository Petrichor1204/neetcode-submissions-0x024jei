class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # prev = ba

        prev = strs[0]
        for word in strs[1:]:
            i = 0
            while i < min(len(word), len(prev)) and word[i] == prev[i]:
                i += 1
            prev = word[:i]
           
        return prev

        
            
            
