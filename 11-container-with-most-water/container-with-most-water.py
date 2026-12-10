class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height) 
        maxArea = 0
        i = 0 
        j = n -1 
        while i < j :
            minHeight = min(height[i] , height[j])
            maxWidth = j - i 
            area = minHeight * maxWidth 
            maxArea = max(area ,maxArea)
            if height[i] < height[j]:
                i+=1 
            else:
                j-=1

        return maxArea