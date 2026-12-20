class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        freq={}
        for words in strs:
            key="".join(sorted(words))
            if key not in freq:
                freq[key]=[]
            freq[key].append(words)
        return list(freq.values())