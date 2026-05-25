def calculate_shipping(weight, distance):
    # Basic rate calculation: $5 flat fee + $0.50 per kg + $0.10 per km
    cost = 5.0 + (weight * 0.5) + (distance * 0.1)
    return cost

print("Shipping Calculator Initialized.")
