# 416. Partition Equal Subset Sum
# Time: O(n * sum) | Space: O(sum)
# If the total is odd, no equal split exists. Otherwise target = total // 2,
# and the question becomes: can some subset reach target? Keep a set of
# every sum reachable so far; for each number, each old sum either takes it
# (t + num) or skips it (t). Return True as soon as target shows up.

class Solution(object):
    def canPartition(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        if sum(nums) % 2:
            return False

        dp = set()
        dp.add(0)
        target = sum(nums) // 2

        for i in range(len(nums) - 1, -1, -1):
            nextDP = set()
            for t in dp:
                if target in dp:
                    return True
                nextDP.add(t + nums[i])
                nextDP.add(t)
            dp = nextDP

        return target in dp