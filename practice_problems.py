"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    # Your implementation here
    seen = set()
    for pid in product_ids:
        if pid in seen:
            return True
        seen.add (pid)
        return False 
    pass


"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""
from collections import deque 
class TaskQueue:
    def __init__(self):
        self._q = deque()
        # Your initialization here
        pass

    def add_task(self, task):
        self._q.append(task)
        pass

    def remove_oldest_task(self):
        if not self._q:
            return None
        return self.q.popleft()
        pass


"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    def __init__(self):
        self._seen = set()
        pass

    def add(self, value):
        self._seen.add(value)
        pass

    def get_unique_count(self):
        return len(self._seen)
        pass
"""Justification:
Problem 1 uses a set because it efficiently tracks unique product IDs and allows fast duplicate detection.
Each membership check and insert runs in average O(1) time, making the overall runtime O(n).

Problem 2 uses a queue (deque) to maintain tasks in FIFO order.
Appending and removing from the front both run in O(1) time, which is more efficient than using a list.

Problem 3 uses a set to store only unique values from the stream.
Adding values and retrieving the unique count both run in average O(1) time.
"""