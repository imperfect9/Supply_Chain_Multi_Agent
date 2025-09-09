import pandas as pd
import matplotlib.pyplot as plt

# Load data
try:
    df = pd.read_csv('supply_chain.csv')  # Kaggle dataset
except FileNotFoundError:
    print("Please upload 'supply_chain.csv' from Kaggle")
    exit()

inventory = df['inventory'].values[:10]  # Small batch
demand = df['demand'].values[:10]

# Simple agent simulation (LangGraph not strictly needed for beginner)
class SupplyChainAgent:
    def __init__(self, inventory, demand):
        self.inventory = inventory
        self.demand = demand
        self.costs = []

    def step(self):
        for i in range(len(self.inventory)):
            allocated = min(self.inventory[i], self.demand[i])
            self.inventory[i] -= allocated
            self.demand[i] *= 1.1  # Simulate demand increase
            cost = self.inventory[i] * 10 + self.demand[i] * 5
            self.costs.append(cost)

# Run simulation
agent = SupplyChainAgent(inventory, demand)
agent.step()

# Visualize
plt.plot(agent.costs)
plt.title('Supply Chain Costs Over Time')
plt.xlabel('Time Step')
plt.ylabel('Cost ($)')
plt.show()

# Save results
pd.DataFrame({'Costs': agent.costs}).to_csv('supply_chain_costs.csv')
print("Results saved to 'supply_chain_costs.csv'")