// 1480. Running Sum of 1d Array
// Time: O(n) | Space: O(n) for the result
// Each running sum is the previous running sum plus the current number,
// so build it in one pass instead of re-adding from index 0 every time.
// (First attempt used a nested loop: correct, but O(n^2).)

class Solution {
public:
    vector<int> runningSum(vector<int>& nums) {
        int l = nums.size();
        vector<int> res(l, 0);

        res[0] = nums[0];
        for (int i = 1; i < l; i++) {
            res[i] = res[i - 1] + nums[i];
        }
        return res;
    }
};