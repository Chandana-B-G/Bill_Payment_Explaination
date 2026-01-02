def process_payment(user_id, amount, method):
    """
    Simulate payment processing
    """
    return {
        "status": "success",
        "user_id": user_id,
        "amount": amount,
        "method": method,
        "message": f"Payment of ₹{amount} completed successfully using {method}"
    }
