"""
File: node.py
Lab6-Prob1
Author: Charles Edwards
"""

class Node(object):
    """Nodes for singly linked structures."""

    def __init__(self, data, next = None):
        """Instantiates a Node with default next of None"""
        self.data = data
        self.next = next
