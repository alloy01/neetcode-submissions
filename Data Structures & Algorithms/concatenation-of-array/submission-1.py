class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []

        for i in range(len(nums) * 2):
            num = 0
            if i < len(nums):
                num = nums[i]
            else:
                num = nums[i - len(nums)]
            ans.append(num)

        return ans