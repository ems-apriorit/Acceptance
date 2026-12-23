import smtplib
from email.message import EmailMessage
from config import SENSITIVE_DATA_PATH
address = SENSITIVE_DATA_PATH
from login import read_csv_to_list

creds = read_csv_to_list(address)

def cc_bcc():
    ext = f"{creds[22]}"
    int = f"{creds[16]}"
    cc_in = f"{creds[17]}"
    cc_out = [creds[21],creds[29]]
    bcc_in = f"{creds[17]}"
    bcc_out = [creds[21],creds[29]]
    smtp_host_in = f"{creds[14]}"
    smtp_host_out = f"{creds[15]}"
    smtp_port = 587
    body = "test body"

    # inbound messages cc and bcc
    # CC
    msg = EmailMessage()
    msg["From"] = ext
    msg["To"] = int
    msg["Cc"] = cc_in
    # Keep Bcc out of the message headers so recipients do not see blind copies
    msg["Subject"] = "CC inbound"
    msg.set_content(body)

    with smtplib.SMTP(smtp_host_in, smtp_port, timeout=30) as server:
        server.ehlo()
        server.send_message(
            msg,
            from_addr=ext,
            to_addrs=[int, cc_in],
        )

    # BCC
    msg = EmailMessage()
    msg["From"] = ext
    msg["To"] = int
    # Keep Bcc out of the message headers so recipients do not see blind copies
    msg["Subject"] = "BCC inbound"
    msg.set_content(body)

    with smtplib.SMTP(smtp_host_in, smtp_port, timeout=30) as server:
        server.ehlo()
        server.send_message(
            msg,
            from_addr=ext,
            to_addrs=[int, bcc_in],
        )

    # outbound messages cc and bcc
    # CC
    msg = EmailMessage()
    msg["From"] = int
    msg["To"] = ext
    msg["Cc"] = ", ".join(cc_out)
    # Keep Bcc out of the message headers so recipients do not see blind copies
    msg["Subject"] = "CC outbound"
    msg.set_content(body)

    with smtplib.SMTP(smtp_host_out, smtp_port, timeout=30) as server:
        server.ehlo()
        server.send_message(
            msg,
            from_addr=int,
            to_addrs=[ext, *cc_out]
        )
    
    # BCC
    msg = EmailMessage()
    msg["From"] = int
    msg["To"] = ext
    # Keep Bcc out of the message headers so recipients do not see blind copies
    msg["Subject"] = "BCC outbound"
    msg.set_content(body)

    with smtplib.SMTP(smtp_host_out, smtp_port, timeout=30) as server:
        server.ehlo()
        server.send_message(
            msg,
            from_addr=int,
            to_addrs=[ext, *bcc_out],
        )


# ccbcc()
