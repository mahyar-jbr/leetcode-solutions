// 125. Valid Palindrome (C++)
// Time: O(n) | Space: O(1)
// Two pointers from both ends. Skip anything that isn't alphanumeric,
// compare the rest case-insensitively, and move inward. Any mismatch
// means it's not a palindrome.

class Solution {
public:
    bool isPalindrome(string s) {
        int l = 0;
        int r = s.size() - 1;

        while (l < r) {
            if (!isalnum(s[l])) {
                l++;
            } else if (!isalnum(s[r])) {
                r--;
            } else {
                if (tolower(s[l]) != tolower(s[r])) {
                    return false;
                }
                l++;
                r--;
            }
        }
        return true;
    }
};