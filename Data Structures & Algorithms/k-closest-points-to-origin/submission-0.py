class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = [((i**2+j**2),(i,j)) for (i,j)in points]
        heapq.heapify(heap)
        print(heap)
        res = []
        for i in range(k):
            _,b = heapq.heappop(heap)
            print(b)
            res.append(list(b))
        return res