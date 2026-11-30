import asyncio
import os
from email.message import EmailMessage

import aiosmtplib

DESTINATAIRE = "votre.adresse@gmail.com"  # l'adresse de votre compte Resend


async def main() -> None:
    message = EmailMessage()
    message["From"] = os.environ["SMTP_FROM"]
    message["To"] = DESTINATAIRE
    message["Subject"] = "test"
    message.set_content("test")

    try:
        await aiosmtplib.send(
            message,
            hostname=os.environ["SMTP_HOST"],
            port=int(os.environ["SMTP_PORT"]),
            start_tls=True,
            username=os.environ["SMTP_USER"],
            password=os.environ["SMTP_PASSWORD"],
        )
        print("ENVOYÉ")
    except Exception as exc:
        print(type(exc).__name__)
        print(repr(exc))


asyncio.run(main())