class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n == 0:
            return 0
        preMax = [0] * n
        postMax = [0] * n

        preMax[0] = height[0]
        for i in range(1, n):
            preMax[i] = max(preMax[i - 1], height[i])
        
        postMax[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            postMax[i] = max(postMax[i + 1], height[i])
        
        res = 0
        for i in range(n):
            res += min(preMax[i], postMax[i]) - height[i]
        return res
            