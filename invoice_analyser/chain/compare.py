def compare_invoices(carrier_claim, our_estimate, threshold):
    """
    carrier_claim: dict with keys 'amount', 'minutes', 'rate', 'destination_name'
    our_estimate: dict with keys 'amount', 'minutes', 'rate', 'destination_name'
    threshold: float (e.g., 100.0 for $100)
    """
    diff = carrier_claim["amount"] - our_estimate["amount"]
    if abs(diff) > threshold:
        reason = f"Carrier billed at {carrier_claim['rate']} for {carrier_claim['destination_name']}, but our data shows {our_estimate['minutes']} minutes at {our_estimate['rate']} (should be {our_estimate['amount']})."
        return {
            "dispute": True,
            "reason": reason,
            "carrier": carrier_claim,
            "ours": our_estimate,
            "difference": diff,
        }
    return {"dispute": False, "difference": diff}


if __name__ == "__main__":
    carrier = {"amount": 50000, "minutes": 12000, "rate": 0.06, "destination_name": "X"}
    ours = {"amount": 48000, "minutes": 12000, "rate": 0.05, "destination_name": "X"}
    # print(compare_invoices(carrier, ours, 1000))
