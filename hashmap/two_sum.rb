# 1. Two Sum (Ruby)
# Time: O(n) | Space: O(n)
# One pass with a hash of value -> index. For each number, check whether
# its complement (target - n) was already seen; if so, return both indexes.
# Check before inserting so a number never pairs with itself.

# @param {Integer[]} nums
# @param {Integer} target
# @return {Integer[]}
def two_sum(nums, target)
  seen = {}
  nums.each_with_index do |n, i|
    rest = target - n
    return [seen[rest], i] if seen.key?(rest)
    seen[n] = i
  end
end