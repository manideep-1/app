class Solution {
public:
    vector<int> plusOne(vector<int>& digits) {
        // Schoolbook addition of the number 1: walk every digit from the right with a carry.
        // (The digits can be longer than any built-in integer, so we add digit by digit.)
        vector<int> result(digits.size());
        int carry = 1;
        for (int i = (int)digits.size() - 1; i >= 0; i--) {
            int sum = digits[i] + carry;
            result[i] = sum % 10;
            carry = sum / 10;
        }
        // A carry left over means the number grew by one digit.
        if (carry > 0) result.insert(result.begin(), carry);
        return result;
    }
};
