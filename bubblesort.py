class Solution:
    def bubbleSort(self, arr):
        n = len(arr)
        for i in range(n):
            for j in range(0, n-i-1):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
        return arr

arr = [7, 4, 1, 5, 3]
sol = Solution()
sorted_arr = sol.bubbleSort(arr)

print("Original Array: [7, 4, 1, 5, 3]")
print("Sorted Array:  ", ' '.join(map(str, sorted_arr)))