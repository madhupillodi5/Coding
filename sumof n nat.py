class Solution:
    def sumOfFirstN(self, N):
        if N == 0:
            return 0
        return N + self.sumOfFirstN(N - 1)
sol = Solution()
print(sol.sumOfFirstN(5))

