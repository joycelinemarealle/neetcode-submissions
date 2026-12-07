
class Node:
    def __init__(self,key,val):
        self.key = key
        self.val = val
        self.prev, self.next = None, None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {} #key to node address
        self.left, self.right = Node(0,0), Node(0,0) 
        #dummy nodes Node(0)

        #connect nodes to each other put new node in between
        #left least recently used
        #right most recenlty used
        self.left.next = self.right
        self.right.prev = self.left

    #removes node from list using pointers
    def remove(self, node):
        #save pointers node in middle move pointer 
        prev,nxt = node.prev,node.next

        #connect prev to next node
        prev.next, nxt.prev = nxt,prev 
    
    #add node to right as most recent
    def insert(self,node):
        #insert just before right most node
        #save pointers
        prev,nxt = self.right.prev, self.right

        #take node and connect to prev and nxt nodes
        prev.next = node
        nxt.prev = node

        #connect node to nearby nodes
        node.prev, node.next = prev, nxt
    
    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        else:
            return -1

        #also need to update the most recent it becomes
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        #add new node
        self.cache[key] = Node(key,value)
        #insert right most recent
        self.insert(self.cache[key])

            #check if at capacity then evict LRU + delete from hash map
        if len(self.cache) > self.cap:
            lru= self.left.next
            self.remove(lru)

            #remove from hash map
            del self.cache[lru.key]
            #that is why decided to store the key

        
#solution
# all operation O(1) 
#hash map store key, value (key value is address of nodes)
#for every node key value, 2 ppointers
#doubly linkedlist. has two pointers left, and right( least on left and most recent on ). each node 2 pointers prev and future. adding nodes in between
#for every,put if exist update value if not add. move  that node to become most recent. change pointer of most recent.heck if capacity full evict by moving pointer of Least recent to second last and add new node at right most recent to the node adding
#for every get. if not present reutnr -1, if present return value
#helper remove - unlink by connnect prev to next node
#helper insert insert node just before right
#get key check not in cache  return  -1. if it is remove node from list and insert near right so recenlty used, return nodes value
#put : if key exists update remove old node from list + update node value 2) if at capacity take node right of left most, remove it from list, delete key in hashmpa