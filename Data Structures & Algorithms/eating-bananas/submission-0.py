class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def hours_needed(speed:int)-> int:
            total = 0
            for pile in piles:
                total += (pile + speed - 1) // speed
            return total
        low, high = 1, max(piles)
        ans = high

        while low <= high:
            mid = low + (high - low) // 2

            if hours_needed(mid) <= h:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1
        return ans