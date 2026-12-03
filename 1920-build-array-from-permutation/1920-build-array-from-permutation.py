class Solution:
    def buildArray(self, nums):
        n = len(nums)
        for i in range(n):
            nums[i] += (nums[nums[i]] % n) * n
        for i in range(n):
            nums[i] //= n
        return nums

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna