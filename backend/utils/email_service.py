import os
import requests

def send_email(to_email: str, subject: str, body: str) -> bool:
    api_key = os.getenv("BREVO_API_KEY")
    sender_email = os.getenv("BREVO_SENDER_EMAIL", "varunclg5@gmail.com")
    sender_name = os.getenv("BREVO_SENDER_NAME", "Lexora")

    if not api_key or not sender_email:
        print("Email error: BREVO_API_KEY or BREVO_SENDER_EMAIL is missing")
        return False

    try:
        response = requests.post(
            "https://api.brevo.com/v3/smtp/email",
            headers={
                "accept": "application/json",
                "api-key": api_key,
                "content-type": "application/json",
            },
            json={
                "sender": {"name": sender_name, "email": sender_email},
                "to": [{"email": to_email}],
                "subject": subject,
                "textContent": body,
            },
            timeout=10,
        )
        if response.status_code in (200, 201, 202):
            return True
        print("Brevo API error:", response.status_code, response.text)
        return False
    except Exception as e:
        print("Email sending exception:", repr(e))
        return False