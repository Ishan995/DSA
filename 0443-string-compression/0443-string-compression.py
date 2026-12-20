class Solution:
    def compress(self, chars: list[str]) -> int:
        n = len(chars)
        l = 0
        r = 0

        while r < n:
            char = chars[r]
            count = 0

            while r < n and chars[r] == char:
                count += 1
                r += 1

            chars[l] = char
            l += 1

            if count > 1:
                for digit in str(count):
                    chars[l] = digit
                    l += 1

        return l



