class Solution:
    def selectionSort(self, arr):
        for i in range(len(arr)):
            min_i = i
            for j in range(i+1, len(arr)):
                if arr[j] < arr[min_i]:
                    min_i = j
            arr[i], arr[min_i] = arr[min_i], arr[i]
        return arr

arr = [7, 4, 1, 5, 3]
sol = Solution()
ans = sol.selectionSort(arr)
print('Sorted Array:', ' '.join(map(str, ans)))