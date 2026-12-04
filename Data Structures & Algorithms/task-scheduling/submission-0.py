class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = defaultdict()
        for task in tasks:
            count[task] = 1 + count.get(task,0)
        heap =[c for c in count.values()]
        heapq.heapify_max(heap)
        q = deque()
        time = 0
        while heap or q:
            time += 1

            if heap:
                cnt = heapq.heappop_max(heap) - 1
                if cnt:
                    q.append((cnt,time+n))
            if q and q[0][1] == time:
                heapq.heappush_max(heap,q.popleft()[0])

                
        
        return time