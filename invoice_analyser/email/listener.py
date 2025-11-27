import os
from exchangelib import Credentials, Account, DELEGATE
from exchangelib.items import Message, FileAttachment
from exchangelib.folders import Inbox


def listen_for_invoices(email, password, mailbox="inbox"):
    creds = Credentials(email, password)
    account = Account(email, credentials=creds, autodiscover=True, access_type=DELEGATE)
    inbox = account.inbox
    for item in inbox.filter(is_read=False):
        if item.attachments:
            for attachment in item.attachments:
                if isinstance(attachment, FileAttachment) and attachment.name.endswith(
                    ".xlsx"
                ):
                    file_path = os.path.join("attachments", attachment.name)
                    with open(file_path, "wb") as f:
                        f.write(attachment.content)
                    print(f"Saved attachment: {file_path}")
                    return (
                        item.subject,
                        item.body,
                        attachment.name,
                        file_path,
                        item.sender.email_address,
                    )
    return None, None, None, None, None


if __name__ == "__main__":
    # Example usage
    email = os.getenv("IAAGENIE")
    password = os.getenv("MAIL_PASSWORD")
    subject, body, filename, filepath, sender = listen_for_invoices(email, password)
    print(subject, body, filename, filepath, sender)
