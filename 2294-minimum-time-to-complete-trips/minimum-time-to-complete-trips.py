class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        n = len(time)
        l,h = min(time),min(time) * totalTrips
        ans = 0
        while l <= h:
            mid = (l + h) // 2
            def check(t):
                trips = 0
                for i in time:
                    trips += t // i
                return trips >= totalTrips
            if check(mid):
                ans = mid
                h = mid - 1
            else:
                l = mid + 1
        return ans
                