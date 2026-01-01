def calculate_shipping_cost(weight, distance):
    base_cost = 50
    weight_rate = 10
    distance_rate = 5
    total_cost = base_cost + (weight * weight_rate) + (distance * distance_rate)
    return total_cost
def apply_discount(cost):
    if cost > 500:
        discount = cost * 0.15
    elif 300 <= cost <= 500:
        discount = cost * 0.10
    else:
        discount = 0
    final_cost = cost - discount
    return final_cost
weight = float(input("Enter package weight (kg): "))
distance = float(input("Enter shipping distance (km): "))
initial_cost = calculate_shipping_cost(weight, distance)
final_cost = apply_discount(initial_cost)
print("\n----- Shipping Summary -----")
print(f"Initial Cost: ${initial_cost:.2f}")
print(f"Final Cost after discount (if any): ${final_cost:.2f}")
