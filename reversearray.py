class Solution:
    def reverseArray(self, arr):
        arr[:] = arr[::-1]
        return arr

sol = Solution()
print(sol.reverseArray([1, 2, 3, 4, 5]))  # [5, 4, 3, 2, 1]
print(sol.reverseArray([10, 20, 30]))     # [30, 20, 10]
