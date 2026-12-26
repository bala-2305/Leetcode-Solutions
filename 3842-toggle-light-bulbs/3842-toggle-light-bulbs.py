class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = [False]*101
        for i in bulbs:
            on[i] = not on[i]
        return [i for i in range(1,101) if on[i]]
