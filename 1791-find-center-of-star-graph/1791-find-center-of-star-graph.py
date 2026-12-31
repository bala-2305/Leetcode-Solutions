class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return next(i for i in edges[0] if i in edges[1])