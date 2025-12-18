import random
from cashier import Cashier
class MarketModel:
    """A market simulation model with multiple cashiers."""

    def __init__(self, num_cashiers, total_time, avg_processing_time, arrival_probability):
        """Initialize a market with specified number of cashiers and simulation parameters."""
        self.cashiers = [Cashier(i + 1) for i in range(num_cashiers)]
        self.total_time = total_time
        self.avg_processing_time = avg_processing_time
        self.arrival_probability = arrival_probability

    def run_simulation(self):
        """Simulates the market for the specified total running time."""
        for time in range(self.total_time):
            # Determine if a new customer arrives based on the probability
            if random.random() < self.arrival_probability:
                # Choose a random cashier and add a customer with initial wait time
                cashier = random.choice(self.cashiers)
                cashier.add_customer(0)  # New customer with initial wait time 0

            # Each cashier processes a customer if they have one in their line
            for cashier in self.cashiers:
                cashier.serve_customer(self.avg_processing_time)

    def print_results(self):
        """Prints the simulation results."""
        print("---------------------------------------------------")
        print("CASHIER CUSTOMERS  AVERAGE   LEFT IN")
        print("        PROCESSED  WAIT TIME LINE")
        for cashier in self.cashiers:
            print(cashier.number, "      ",
                  cashier.customers_served, "       ",
                  round(cashier.average_wait_time(), 2), "      ",
                  cashier.customers_left_in_line())

# Run a test simulation
def test_market_simulation():
    total_time = int(input("Enter the total running time: "))
    avg_processing_time = int(input("Enter the average processing time per customer: "))
    arrival_probability = float(input("Enter the probability of a new arrival (0 to 1): "))
    num_cashiers = int(input("Enter the number of cashiers: "))

    market = MarketModel(num_cashiers, total_time, avg_processing_time, arrival_probability)
    market.run_simulation()
    market.print_results()

test_market_simulation()
