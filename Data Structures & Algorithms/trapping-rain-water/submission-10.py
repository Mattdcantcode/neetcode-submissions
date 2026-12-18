class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left = 0
        right = n-1
        left_max = 0
        right_max = 0
        total = 0
        while height[left] == 0:
            left += 1
            if left == n:
                return total
        while height[right] == 0:
            right -= 1
        while left < right:
            if height[left] >= left_max:
                left_max = height[left]
            if height[right] >= right_max:
                right_max = height[right]
          
            if left_max < right_max:
                left += 1
                if left == right:
                    return total
                if left_max - height[left] > 0:
                    total += left_max - height[left]
            else:
                right -= 1
                if left == right:
                    return total
                if right_max - height[right] > 0:
                    total += right_max - height[right]
        return total