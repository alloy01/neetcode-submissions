class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = defaultdict(list)
        for s in strs:
            s_sorted = ''.join(sorted(s))
            ans[s_sorted].append(s)

        return list(ans.values())
