class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix=strs[0]
        for word in strs:
            while not word.startswith(prefix):
                prefix=prefix[0:-1]
        return prefix
        