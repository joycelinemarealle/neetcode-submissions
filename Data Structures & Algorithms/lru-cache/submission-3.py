class Node:
    def __init__(self,key,val):
        self.key = key
        self.val = val
        self.prev, self.next = None,None

class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity #evict
        self.cache = {} #key value
        #store LRU, MRU
        self.left,self.right = Node(0,0), Node(0,0)
        self.left.next,self.right.prev = self.right, self.left
        
        
    def remove(self,node):
        #TODO unlink node in the list connect prev +next
        prev,nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    def insert(self,node):
        #TODO add node just before MRU self.right
        prev,nxt = self.right.prev, self.right
        prev.next = node
        nxt.prev = node
        node.prev, node.next = prev, nxt

    def get(self, key: int) -> int:
        #check if key in cache if not -1, then update MRU
        if key in self.cache:
            #update the node to most recent
            #remove node where it is on list and move to MRU
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            #remove unlink
            self.remove(self.cache[key])
        self.cache[key] = Node(key,value)
        self.insert(self.cache[key])

        #check capacity
        if len(self.cache) > self.cap:
            #evict LRU and del keyva from map
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
        


        

#keep track of key value hashmpa and recency order using doubly linkedlist (LRU -> MRU)
#key value key int hash map. LL(key value , prev, next) and add nodes in between the dummy left and dummy right.
#for get , 1)check key if present and return if not -1 2)update the key as MRU
#for put if key exists update it, if not add in hash map 2) update the node to become MRU 3)if capacity reached kick out LRU and del key from hash map
