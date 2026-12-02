class Solution:
    def reverse(self, x: int) -> int:
        sign = [1, -1][x < 0]
        rev, x = 0, abs(x)
        while x:
            x, mod = divmod(x, 10)
            if rev > (2**31 - 1 - mod) // 10:
                return 0
            rev = rev * 10 + mod
        return sign * rev   