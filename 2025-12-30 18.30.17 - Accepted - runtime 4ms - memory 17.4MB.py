class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        arr_set = set(arr)
        missing_count = 0
        num = 0
        while missing_count < k:
            num += 1
            if num not in arr_set:
                missing_count += 1
        return num