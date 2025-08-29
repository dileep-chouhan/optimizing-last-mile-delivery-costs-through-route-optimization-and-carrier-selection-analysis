import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.optimize import linprog
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
# Number of deliveries
num_deliveries = 100
# Generate synthetic data
data = {
    'Delivery_ID': range(1, num_deliveries + 1),
    'Origin_Lat': np.random.uniform(34, 35, num_deliveries),
    'Origin_Long': np.random.uniform(-118, -117, num_deliveries),
    'Destination_Lat': np.random.uniform(34, 35, num_deliveries),
    'Destination_Long': np.random.uniform(-118, -117, num_deliveries),
    'Weight_kg': np.random.uniform(1, 10, num_deliveries),
    'Distance_km': np.random.uniform(1, 50, num_deliveries),
    'Carrier': np.random.choice(['A', 'B', 'C'], size=num_deliveries),
    'Carrier_Cost_per_km': np.random.uniform(0.5, 2, num_deliveries)
}
df = pd.DataFrame(data)
# Calculate total cost per delivery
df['Total_Cost'] = df['Distance_km'] * df['Carrier_Cost_per_km']
# --- 2. Analysis: Route Optimization (Simplified Linear Programming) ---
# This is a simplified example.  Real-world route optimization is far more complex
# and would involve algorithms like Dijkstra's or more sophisticated techniques.
# Objective: Minimize total cost
c = df['Total_Cost'].values
# Constraints:  Each delivery must be assigned to one carrier
A = np.zeros((num_deliveries, 3)) # 3 carriers
for i in range(num_deliveries):
    A[i, ord(df['Carrier'][i]) - ord('A')] = 1
b = np.ones(num_deliveries)
# Bounds:  Non-negative costs
bounds = [(0, None)] * len(c)
# Solve the linear program
result = linprog(c, A_eq=A, b_eq=b, bounds=bounds, method='highs')
#print(result) # Uncomment to see detailed results from linprog
optimized_cost = result.fun
print(f"Optimized total delivery cost: ${optimized_cost:.2f}")
# --- 3. Analysis: Carrier Selection ---
carrier_costs = df.groupby('Carrier')['Total_Cost'].sum()
print("\nTotal cost per carrier:")
print(carrier_costs)
# --- 4. Visualization ---
plt.figure(figsize=(12, 6))
# Carrier cost comparison
plt.subplot(1, 2, 1)
sns.barplot(x=carrier_costs.index, y=carrier_costs.values)
plt.title('Total Cost per Carrier')
plt.ylabel('Total Cost ($)')
# Distance vs. Cost scatter plot
plt.subplot(1, 2, 2)
sns.scatterplot(x='Distance_km', y='Total_Cost', hue='Carrier', data=df)
plt.title('Distance vs. Total Cost')
plt.xlabel('Distance (km)')
plt.ylabel('Total Cost ($)')
plt.tight_layout()
output_filename = 'delivery_cost_analysis.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")