import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
import sys

# 1. SETUP PATHS
script_dir = os.path.dirname(__file__)
file_path = os.path.join(script_dir, 'airline_passenger_satisfaction.csv')

# 2. LOAD & CLEAN DATA
try:
    df = pd.read_csv(file_path)
    print("Success: Airline Dataset Loaded!")
    
    # Remove unnecessary columns (Index and ID)
    df.drop(columns=['Unnamed: 0', 'id'], inplace=True, errors='ignore')
    
    # Fill missing values in Arrival Delay (standard practice is 0 or mean)
    df['Arrival Delay in Minutes'] = df['Arrival Delay in Minutes'].fillna(0)
except FileNotFoundError:
    print(f"Error: Could not find file at {file_path}")
    sys.exit()

# 3. ANALYSIS: SERVICE ATTRIBUTE SCORES
# We want to compare average scores of various services by satisfaction level
services = ['Inflight wifi service', 'Departure/Arrival time convenient', 
            'Ease of Online booking', 'Gate location', 'Food and drink', 
            'Online boarding', 'Seat comfort', 'Inflight entertainment', 
            'On-board service', 'Leg room service', 'Baggage handling', 
            'Checkin service', 'Inflight service', 'Cleanliness']

# Grouping by satisfaction and getting the mean of all services
service_analysis = df.groupby('satisfaction')[services].mean().T

# 4. VISUALIZATION: THE SATISFACTION HEATMAP
plt.figure(figsize=(14, 8))

# Subplot 1: Heatmap (Identify major score gaps)
plt.subplot(1, 2, 1)
sns.heatmap(service_analysis, annot=True, cmap='RdYlGn', fmt=".2f", cbar=False)
plt.title('Service Ratings: Satisfied vs Dissatisfied')

# Subplot 2: Satisfaction by Travel Class
plt.subplot(1, 2, 2)
sns.countplot(data=df, x='Class', hue='satisfaction', palette='viridis')
plt.title('Satisfaction Distribution by Class')

plt.tight_layout()
plt.show()

# 5. BUSINESS INSIGHT: IDENTIFYING THE "GAP"
# Calculate the difference between satisfied and dissatisfied scores
service_analysis['Gap'] = service_analysis['satisfied'] - service_analysis['neutral or dissatisfied']
critical_area = service_analysis['Gap'].idxmax()

print("\n--- Executive Summary ---")
print(f"Total Passengers Analyzed: {len(df):,}")
print(f"Critical Improvement Area: {critical_area}")
print(f"Insight: Dissatisfied passengers rated '{critical_area}' significantly lower than satisfied ones.")