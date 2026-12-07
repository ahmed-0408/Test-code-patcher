def calculate_discount(price: float, customer_type: str) -> float:
    """
    Calculate the final price after applying a customer discount.
    Discounts apply for silver customers at 10% off and gold customers at 20% off
    when the price is **greater than or equal to** 100.
    """
    # Apply silver discount for price >= 100
    if customer_type == "silver" and price >= 100:
        return price * 0.90

    # Apply gold discount for price >= 100
    if customer_type == "gold" and price >= 100:
        return price * 0.80

    # No discount applies
    return price
