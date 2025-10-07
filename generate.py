import pandas as pd
import random

def generate_taxi_demand_dataset(num_entries=300, filename="taxi_demand_dataset.xlsx"):
    # Possible start locations (increasing demand order)
    locations = [
        "Tambaram", "Velachery", "Guindy", "T Nagar", 
        "Adyar", "Nungambakkam", "Anna Nagar", "Central", "Airport"
    ]

    data = []
    for _ in range(num_entries):
        start_location = random.choice(locations)
        distance = round(random.uniform(2, 25), 2)
        rain = random.choice(["Yes", "No"])
        weekday = random.choice(["Yes", "No"])  # Yes = weekday, No = weekend
        hour = random.randint(0, 23)

        # Base demand
        demand = 20

        # Demand adjustments
        demand += locations.index(start_location) * 5   # more central = higher demand
        demand += 10 if rain == "Yes" else 0            # rain increases demand
        demand += 5 if weekday == "No" else 0           # weekends more demand
        if 7 <= hour <= 9 or 17 <= hour <= 20:
            demand += 15  # peak hours
        elif 22 <= hour <= 23 or 0 <= hour <= 4:
            demand -= 10  # low late-night hours

        # Add random variation, ensure demand >= 5
        demand = max(5, demand + random.randint(-5, 5))

        data.append([start_location, distance, rain, weekday, hour, demand])

    # Create DataFrame
    df = pd.DataFrame(data, columns=[
        "start_location", "distance_km", "rain", "weekday", "hour", "pickups_demand"
    ])

    # Save to Excel
    df.to_excel(filename, index=False)
    print(f"Dataset with {num_entries} entries saved as '{filename}'.")

# Example usage:
generate_taxi_demand_dataset(1000, "taxi_demand_1000.xlsx")
