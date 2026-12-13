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
        
#mono increasing one direction, seconds window is 300 seconds
#hit add lists deque store timestmaps and remove expired timestamps
#getHit window is 300 so if timestamp - first value >=300 then we remove it from window. popleft (deque)
#return len of hits map
#dynamically sliding window problem

# Your HitCounter object will be instantiated and called as such:
# obj = HitCounter()
# obj.hit(timestamp)
# param_2 = obj.getHits(timestamp)
