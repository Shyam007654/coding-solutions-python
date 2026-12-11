# Problem: 201. Bitwise AND of Numbers Range
# Approach: Shift 'left' and 'right' right until they match, then shift back left.


class Solution:
    def rangeBitwiseAnd(self, left, right):
        shift = 0
        while left < right:
            left >>= 1
            right >>= 1
            shift += 1
        return left << shift
