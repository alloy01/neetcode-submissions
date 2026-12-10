class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        p = 0
        for e in range(len(nums)):
            if nums[e] != val:
                nums[p] = nums[e]
                p += 1
            
        return p