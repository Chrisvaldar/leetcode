#295. Find Median from Data Stream

import heapq
class MedianFinder(object):

    def __init__(self):
        self.lower = []
        self.upper = []
        heapq.heapify(self.lower)
        heapq.heapify(self.upper)

    def addNum(self, num):
        """
        :type num: int
        :rtype: None
        """
        if not self.lower or num < -self.lower[0]:
            heapq.heappush(self.lower, -num)
        else:
            heapq.heappush(self.upper, num)
        
        if len(self.lower) - len(self.upper) > 1:
            heapq.heappush(self.upper, -heapq.heappop(self.lower))
        elif len(self.upper) - len(self.lower) > 1:
            heapq.heappush(self.lower, -heapq.heappop(self.upper))
        
    def findMedian(self):
        """
        :rtype: float
        """
        if len(self.lower) > len(self.upper):
            return -self.lower[0]
        elif len(self.upper) > len(self.lower):
            return self.upper[0]
        else:
            return (-self.lower[0] + self.upper[0]) / 2.0

# Time Complexity: Both log(n), where n is the total number of elements in the heaps.
# Space Complexity: No extra space on both methods, so O(1) auxiliary, but throughout lifetime we're keeping 2 heaps that in total hold all integers streamed.

# Follow up question:
# If all integer numbers from the stream are in the range [0, 100]: We can then just make a list with 101 0's as our starting value. When we accept numbers we increment the count of it (based on index) and we also keep a separate variable of total elements so far. Then when we findMedian, we simply traverse that list while decrementing that total by the count of the current integer/2, once it hits <=0, we've found our median. This will be constant time and space, since it will never grow

# If 99% of all integer numbers from the stream are in the range [0, 100]: Same idea, but this time we count how many times we encounter anything that's not in our limits (< 0 or > 100), if its > 100 however, we can just add it to our total normally. When we want to get the median, insteaad of walking n/2 times, we need to update it based on our otuside elements: n/2 - how many <0 ints we found.

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()