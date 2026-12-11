from collections import deque
class HitCounter:

    def __init__(self):
        self.hits = deque()

    def hit(self, timestamp: int) -> None:
        self.hits.append(timestamp)
        
    def getHits(self, timestamp: int) -> int:
        while self.hits:
            diff = timestamp - self.hits[0]
            if diff >= 300:
                self.hits.popleft()
            else:
                break
        return len(self.hits)
        

#window size <= 300 seconds
#dynamicall sliding window
#add and remove timestamps O(1) - dequeu()
#check window size < 300 by timestamp - first value if >= 300 then pop
#memory and timestamp
# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)
