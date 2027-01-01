class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for x, y in points:
            d = (x*x) + (y*y)
            heap.append((d, x, y))
        heapq.heapify(heap)

        ans = []

        for _ in range(k):
            _, x, y = heapq.heappop(heap)
            ans.append([x, y])
        return ans

