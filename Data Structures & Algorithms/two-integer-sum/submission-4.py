class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}

        for i in range(len(nums)):
            k = target - nums[i]
            if hash_map.get(k) != None:
                return [hash_map.get(k), i]
            else:
                hash_map[nums[i]] = i
                
        