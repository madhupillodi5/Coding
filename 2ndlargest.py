class Solution:
    def secondLargestElement(self, array):
        nums = list(set(array))
        if len(nums) < 2:
            return -1
        nums.sort()
        return nums[-2]
sol = Solution()
print(sol.secondLargestElement([5, 6, 7, 2, 3]))