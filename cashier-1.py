class Cashier:
    """A cashier that manages a queue of customers."""

    def __init__(self, number):
        """Initializes a cashier with an empty queue and tracks total customer wait time."""
        self.number = number
        self.queue = []
        self.total_wait_time = 0
        self.customers_served = 0

    def add_customer(self, wait_time):
        """Adds a customer with specified wait time to the cashier's queue."""
        self.queue.append(wait_time)

    def serve_customer(self, processing_time):
        """Serves the next customer based on processing time, updating wait time."""
        if self.queue:
            wait_time = self.queue.pop(0) + processing_time
            self.total_wait_time += wait_time
            self.customers_served += 1

    def average_wait_time(self):
        """Calculates and returns the average wait time."""
        if self.customers_served == 0:
            return 0
        return self.total_wait_time / self.customers_served

    def customers_left_in_line(self):
        """Returns the number of customers left in the line."""
        return len(self.queue)
