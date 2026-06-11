def calculate_discount(previous_orders, current_order):
    total_spending = previous_orders + current_order
    if total_spending > 50000000:
        return 0.1
    else:        return 0.0