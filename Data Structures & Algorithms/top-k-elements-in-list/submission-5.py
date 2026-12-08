class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for num in nums:
            if num not in count:
                count[num] = 0
            count[num] += 1
        # print("count", count)

        heap = []
        for n in count.keys():
            heapq.heappush(heap, (count[n], n))
            # print("heappush", heap)
            if len(heap) > k:
                heapq.heappop(heap)
                # print(">k", heap)

        l = []
        for i in range(len(heap)):
            l.append(heap[i][1])
            # print("l",l)
        return l
    