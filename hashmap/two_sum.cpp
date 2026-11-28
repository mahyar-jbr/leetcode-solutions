// 1. Two Sum (C++)
// Time: O(n) | Space: O(n)
// One pass with a hash map of value -> index. For each number, check
// whether its complement (target - num) was already seen; if so, return
// both indexes. Check before inserting so a number never pairs with itself.

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        unordered_map<int, int> seen;
        int size = nums.size();

        for (int i = 0; i < size; i++) {
            int rest = target - nums[i];
            if (seen.count(rest)) {
                return {seen[rest], i};
            }
            seen[nums[i]] = i;
        }
        return {};
    }
};