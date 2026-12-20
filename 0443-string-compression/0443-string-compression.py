class Solution:
    def compress(self, chars: list[str]) -> int:
        n = len(chars)
        l = 0
        r = 0
        count = 0

        while r < n:
            count += 1

            if r + 1 < n and chars[r] == chars[r + 1]:
                r += 1

            else:
                chars[l] = chars[r]
                l += 1

                if count > 1:
                    for digit in str(count):
                        chars[l] = digit
                        l += 1

                count = 0
                r += 1

        return l

