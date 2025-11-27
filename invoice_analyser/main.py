import os
from invoice_analyser.email.listener import listen_for_invoices
from invoice_analyser.llm.extract_intent import extract_invoice_intent
from invoice_analyser.db.query import get_estimate_from_db
from invoice_analyser.chain.compare import compare_invoices
from invoice_analyser.llm.generate_dispute import generate_dispute_email
from invoice_analyser.email.sender import send_dispute_email


def main():
    # Step 1: Listen for new invoice email
    email = os.getenv("IAAGENIE")
    password = os.getenv("MAIL_PASSWORD")
    subject, body, filename, filepath, sender = listen_for_invoices(email, password)
    settlement_email = os.getenv("SETTLEMENT_EMAIL")
    if not body:
        print("No new invoice email found.")
        return

    # Step 2: Extract intent from email
    intent = extract_invoice_intent(body)
    # Assume intent is a dict with keys: total_amount, period, carrier_name
    # You may need to parse JSON if LLM returns a string
    import json

    if isinstance(intent, str):
        intent = json.loads(intent)
    total_amount = float(intent["total_amount"])
    invoice_month = intent["period"]
    carrier_name = intent["carrier_name"]

    # Step 3: Query Oracle DB for our estimate
    db_user = os.getenv("ORACLE_USER")
    db_password = os.getenv("ORACLE_PASSWORD")
    db_dsn = os.getenv("ORACLE_DSN")
    our_estimate = get_estimate_from_db(
        carrier_name, invoice_month, db_user, db_password, db_dsn
    )
    if not our_estimate:
        print("No estimate found in DB.")
        return

    # Step 4: Compare
    carrier_claim = {
        "amount": total_amount,
        "minutes": our_estimate["our_minutes"],  # You may want to parse from Excel
        "rate": total_amount / our_estimate["our_minutes"],
        "destination_name": "X",  # Placeholder, parse from Excel if needed
    }
    threshold = 500.0
    result = compare_invoices(carrier_claim, our_estimate, threshold)
    if not result["dispute"]:
        print("No dispute needed.")
        return

    # Step 5: Generate dispute email
    email_text = generate_dispute_email(
        carrier_name,
        subject,  # Use subject as invoice number placeholder
        carrier_claim["destination_name"],
        carrier_claim["rate"],
        our_estimate["rate"] if "rate" in our_estimate else carrier_claim["rate"],
        carrier_claim["minutes"],
        result["reason"],
    )

    # Step 6: Send email
    send_dispute_email(
        email, password, settlement_email, f"Dispute: {subject}", email_text
    )


if __name__ == "__main__":
    main()
