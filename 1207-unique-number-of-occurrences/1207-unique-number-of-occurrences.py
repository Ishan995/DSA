class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq={}
        for num in arr:
            freq[num]=freq.get(num,0)+1
            values=freq.values()

            if len(values)==len(set(values)):
                return True 
            else:
                return False
        