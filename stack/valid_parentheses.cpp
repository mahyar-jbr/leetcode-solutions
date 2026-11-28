// 20. Valid Parentheses (C++)
// Time: O(n) | Space: O(n)
// Stack of open brackets. Map each closing bracket to its opener. On a
// closer, the top of the stack must be the matching opener, otherwise the
// string is invalid. At the end, the stack must be empty (nothing left unclosed).

class Solution {
public:
    bool isValid(string s) {
        unordered_map<char, char> pairs = {{')', '('}, {']', '['}, {'}', '{'}};
        vector<char> st;

        for (char c : s) {
            if (pairs.count(c)) {
                if (st.empty() || st.back() != pairs[c]) {
                    return false;
                }
                st.pop_back();
            } else {
                st.push_back(c);
            }
        }
        return st.empty();
    }
};