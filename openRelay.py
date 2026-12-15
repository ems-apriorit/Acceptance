import smtplib
from email.message import EmailMessage
from config import SENSITIVE_DATA_PATH
address = SENSITIVE_DATA_PATH
from login import read_csv_to_list

creds = read_csv_to_list(address)

def open_relay_test():
    msg = EmailMessage()
    msg["From"] = f"{creds[16]}"
    msg["To"] = f"{creds[22]}"
    msg["Subject"] = "Separate envelope and header sender"
    msg.set_content("Body text here.")

    smtp_host = f"{creds[15]}"
    smtp_port = 587

    # Explicit SMTP MAIL FROM (envelope sender)
    envelope_from = f"{creds[28]}"

    try:
        with smtplib.SMTP(smtp_host, smtp_port, timeout=30) as server:
            server.ehlo()
            server.send_message(msg, from_addr=envelope_from)
        return False
    except smtplib.SMTPResponseException as err:
        result = err.smtp_error.decode("utf-8", errors="replace")
        if result == "5.7.1 Unable to Relay":
            return True
        else:
            print(f"Unexpected error happened: {result}")
            return False

# open_relay_test()
if open_relay_test():
    print("(Locked) Open Relay Protection - passed")
else:
    print("(Locked) Open Relay Protection - Failed")
