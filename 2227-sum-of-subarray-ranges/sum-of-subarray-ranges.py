class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total = 0

        for i in range(n):
            mn = nums[i]
            mx = nums[i]

            for j in range(i, n):
                mn = min(mn, nums[j])
                mx = max(mx, nums[j])

                total += mx - mn

        return total