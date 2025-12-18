"""
File: arrayqueue.py
Lab6-Prob1
Author: Charles Edwards
"""

from arrays import Array
from abstractcollection import AbstractCollection

class ArrayQueue(AbstractCollection):
    """An array-based queue implementation."""

    # Simulates a circlular queue within an array

    # Class variable
    DEFAULT_CAPACITY = 10

    # Constructor
    def __init__(self, sourceCollection = None):
        """Sets the initial state of self, which includes the
        contents of sourceCollection, if it's present."""
        # Initalize self._front and self._rear here
        self.items = Array(ArrayQueue.DEFAULT_CAPACITY)
        self._front = 0
        self._rear = 0
        AbstractCollection.__init__(self, sourceCollection)

    # Accessor methods
    def __iter__(self):
        """Supports iteration over a view of self."""
        pass
    
    def peek(self):
        """Returns the item at the front of the queue.
        Precondition: the queue is not empty.
        Raises: KeyError if queue is empty."""
        if self.isEmpty():
            raise KeyError("Queue is empty")
        return self.items[self._front]

    # Mutator methods
    def clear(self):
        """Makes self become empty."""
        self.items = Array(ArrayQueue.DEFAULT_CAPACITY)
        self._front = 0
        self._rear = 0
        self.size = 0

    
    def add(self, item):
        """Inserts item at rear of the queue."""
        if self.size == len(self.items):
            self.resize(2 * len(self.items))  # Double array size if full

        self.items[self._rear] = item
        self._rear = (self._rear + 1) % len(self.items)
        self.size += 1


    def pop(self):
        """Removes and returns the item at the front of the queue.
        Precondition: the queue is not empty."""
        if self.isEmpty():
            raise KeyError("Queue is empty.")

        item = self.items[self._front]
        self.items[self._front] = None  # Help garbage collection
        self._front = (self._front + 1) % len(self.items)
        self.size -= 1

        # Shrink the array if necessary
        if 0 < self.size < len(self.items) // 4:
            self.resize(len(self.items) // 2)

        return item
         
