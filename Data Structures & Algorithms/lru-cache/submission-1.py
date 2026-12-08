class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev, self.next = None, None

class LRUCache:
    def __init__(self, capacity):
        self.cap = capacity
        self.cache = {} #store key to value of node address
        self.left,self.right = Node(0,0), Node(0,0) #store LRU, and MRU

        #connect these dummy nodes new nodes will be in middle
        self.left.next = self.right
        self.right.prev = self.left

    def remove(self, node):
        #TODO
        #since node in middle prev.next point to nxt, nxt.prev point to prev node
        #save pointer
        prev,nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev
    
    def insert(self,node):
        #TODO
        #insert just before the most right
        #save pointer nxt is right node, 
        #prev.nxt, nxt.prev points to node
        #node.prev, node.nxt points to prev Most RC used dummynode
        prev,nxt = self.right.prev, self.right
        prev.next, nxt.prev = node, node
        node.prev, node.next = prev, nxt
    
    def get(self,key:int) -> int:
        if key in self.cache:
            #remove from list and insert to most right to become most recently used#use helperfunction
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        else:
            return -1


    def put(self,key:int, value:int) -> None:
        if key in self.cache:
            self.remove(self.cache[key]) #remove old node from llist
        
        #add/update key val in map
        self.cache[key] = Node(key,value)
        self.insert(self.cache[key]) #move to recently used to right

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]

        

#hash map key:val key int and vl pointer to node
#doubly linkedlist to maintain order of input and O(1) insert and removal. key,val and 2 pointers (prev, next)
#LRU cache will have left and right nodes left is least used, right is most used
#for every get operation , use key to get val from map and the update the new node to most recently used
#for every put operation add key ,val then check . if it exists update if not add len(map) is > capacity then evict the least recently used left most and delete from map key value
        