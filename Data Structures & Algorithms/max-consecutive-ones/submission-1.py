class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_consecutive_ones = 0
        count = 0 

        for n in nums:
            if n == 1:
                count += 1
                max_consecutive_ones = max(max_consecutive_ones, count)
            else:
                count = 0

        return max_consecutive_ones