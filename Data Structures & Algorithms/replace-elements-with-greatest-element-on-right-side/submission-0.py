class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        greatest = -1
        current = 0 

        for i in range(n-1,-1,-1):
            current = arr[i]
            arr[i] = greatest
            greatest = max(current,greatest)
        return arr