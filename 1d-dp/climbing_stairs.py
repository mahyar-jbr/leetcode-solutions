# 70. Climbing Stairs
# Time: O(n) | Space: O(1)
# ways(n) = ways(n-1) + ways(n-2): the last move is either a 1-step or a
# 2-step, so add the ways to reach the two stairs below. Same recurrence as
# Fibonacci. Keep only the last two values instead of a full DP array.

class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        one = 1
        two = 1

        for i in range(n - 1):
            temp = two
            two = one + two
            one = temp

        return two