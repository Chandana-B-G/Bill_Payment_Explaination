def analyze_usage(units):
    """
    Analyze electricity usage and give insights
    """
    if units > 150:
        return "Your electricity usage is significantly higher than average. Consider reducing appliance usage during peak hours."
    elif units > 100:
        return "Your usage is slightly higher than average. Energy-efficient appliances can help reduce the bill."
    else:
        return "Your electricity usage is within normal limits. Good energy management!"
