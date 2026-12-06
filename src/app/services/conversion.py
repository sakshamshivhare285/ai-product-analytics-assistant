def calculate_conversion(subscribers: int, visitors: int) -> float:
    """
    Calculate subscription conversion percentage.

    Business rules:
    - Subscribers and visitors must be integers.
    - Neither value can be negative.
    - Visitors must be greater than zero.
    - Subscribers cannot exceed visitors.
    """

    # 1. Validate input types
    if type(subscribers) is not int:
        raise TypeError("Subscribers must be a whole number.")

    if type(visitors) is not int:
        raise TypeError("Visitors must be a whole number.")

    # 2. Validate negative values
    if subscribers < 0:
        raise ValueError("Subscribers cannot be negative.")

    if visitors < 0:
        raise ValueError("Visitors cannot be negative.")

    # 3. Visitors cannot be zero
    if visitors == 0:
        raise ValueError("Visitors cannot be zero.")

    # 4. Subscribers cannot exceed visitors
    if subscribers > visitors:
        raise ValueError("Subscribers cannot exceed visitors.")

    # 5. Calculate conversion percentage
    conversion_rate = (subscribers / visitors) * 100

    return conversion_rate
