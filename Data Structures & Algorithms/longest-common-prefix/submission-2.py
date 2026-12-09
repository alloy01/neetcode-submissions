class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        strs.sort()
        first = strs[0]
        last = strs[len(strs) - 1]
        min_length = min(len(first), len(last))

        i = 0
        while i < min_length and first[i] == last[i]:
            i += 1

        return first[:i]
