# 242. Valid Anagram (Ruby)
# Time: O(n) | Space: O(1) (at most 26 letter keys per hash)
# Count each character in both strings with a default-0 hash, then
# compare the two count hashes. Anagrams have identical counts.

# @param {String} s
# @param {String} t
# @return {Boolean}
def is_anagram(s, t)
  counts_s = Hash.new(0)
  s.chars.each { |c| counts_s[c] += 1 }

  counts_t = Hash.new(0)
  t.chars.each { |c| counts_t[c] += 1 }

  counts_s == counts_t
end