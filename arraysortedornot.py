class Solution:
    def isSorted(self, nums):
        return all(nums[i] <= nums[i+1] for i in range(len(nums)-1))

sol = Solution()
print(sol.isSorted([1, 2, 2, 4, 5]))  
print(sol.isSorted([1, 3, 2, 4]))     
