class Solution:
    def printNumbersDescending(self, n):
        if n == 0:
            return
        print(n)
        self.printNumbersDescending(n - 1)

sol = Solution()
sol.printNumbersDescending(5)