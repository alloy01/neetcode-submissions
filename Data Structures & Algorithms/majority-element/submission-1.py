class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hash_map = defaultdict(int)
        ans = max_count = 0

        for num in nums:
            hash_map[num] += 1
            if max_count < hash_map[num]:
                ans = num
                max_count = hash_map[num]
        return ans