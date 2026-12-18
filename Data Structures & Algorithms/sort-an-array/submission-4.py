import random
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def quick(arr: list[int]) -> list[int]:
            if len(arr) <= 1:
                return arr

            rand_idx = random.randint(0, len(arr) - 1)
            arr[rand_idx], arr[-1] = arr[-1], arr[rand_idx]

            pi = len(arr) - 1
            i = -1

            for j in range(pi):
                if arr[j] <= arr[pi]:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]

            fpi = i + 1
            arr[fpi], arr[pi] = arr[pi], arr[fpi]

            return quick(arr[:fpi]) + [arr[fpi]] + quick(arr[fpi + 1:])

        return quick(nums)
