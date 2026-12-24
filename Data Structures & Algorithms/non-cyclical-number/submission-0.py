class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        def next_num(n):
            total = 0

            while n:
                d = n % 10
                total += d * d
                n = n // 10
            return total

        while n not in seen:
            seen.add(n)
            n = next_num(n)

            if n == 1:
                return True 
        return False