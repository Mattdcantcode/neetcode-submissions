class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        vol = 0 
        left = 0
        right = 0
        
        while right < n:
            top = 0
            index = n
            while height[left] == 0:
                left += 1
                if left >= n-1:
                    return vol

            right = left + 1

            if right == n:
                    return vol
            gap = left
            while height[right] < height[left]:
                right += 1
                if right == n:
                    for i in range(left+1,n):
                        if height[i] > top:
                            top = height[i]
                            index = i
                        
                    right = index
                    break    
                if left == n-1:
                    return vol
            if right == n:
                    return vol
            h = min(height[gap],height[right])
            for i in range(gap+1,right):
                if h - height[i]>=0:
                    vol = vol + h -height[i]
                else:
                    continue
            left = right
            
        return vol