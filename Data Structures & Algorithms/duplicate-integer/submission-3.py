class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashmap = {}
        for num in nums:
            if hashmap.get(num, 0) >= 1:
                return True
            hashmap[num] = hashmap.get(num, 0) + 1
        return False
        