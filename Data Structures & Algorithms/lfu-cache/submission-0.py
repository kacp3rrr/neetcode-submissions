class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} # stores array of [value, freq, timestamp], using timestamp for tiebreakers
        self.time = 0 

    def get(self, key: int) -> int:
        # increment frequency, set time, return val
        if key not in self.cache:
            return -1
        
        self.cache[key][1] += 1
        self.time += 1
        self.cache[key][2] = self.time
        return self.cache[key][0]

    def put(self, key: int, value: int) -> None:
        # if key is in cache, set value, increment freq, set timestamp
        # if cache is at capacity, evict the least frequently used item
        if self.capacity <= 0:
            return
        
        self.time += 1
        
        # key already exists, update value and surrounding params, return
        if key in self.cache:
            self.cache[key][0], self.cache[key][2] = value, self.time
            self.cache[key][1] += 1
            return
        
        # check if cache is at capacity, and evict the least frequently used item if so
        # if we find two items with the same time frequency, we tiebreak them with the smallest
        # timestamp
        if len(self.cache) >= self.capacity:
            minFreq = minTime = float('inf')
            lfu = None
            for k, (_, freq, time) in self.cache.items():
                if freq < minFreq or (freq == minFreq and time < minTime):
                    minFreq, minTime, lfu = freq, time, k
            
            if lfu is not None:
                del self.cache[lfu]
        
        # add item to LFU cache if it was not there yet
        self.cache[key] = [value, 1, self.time]
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)