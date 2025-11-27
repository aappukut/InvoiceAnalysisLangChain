from exchangelib import Credentials, Account, Message


def send_dispute_email(email, password, to_address, subject, body):
    creds = Credentials(email, password)
    account = Account(email, credentials=creds, autodiscover=True)
    m = Message(
        account=account,
        folder=account.sent,
        subject=subject,
        body=body,
        to_recipients=[to_address],
    )
    m.send_and_save()
    print(f"Dispute email sent to {to_address}")


if __name__ == "__main__":
    # Example usage
    send_dispute_email(
        "your_email",
        "your_password",
        "carrier@example.com",
        "Invoice Dispute",
        "Body text here",
    )
