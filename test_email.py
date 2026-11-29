
from email_sender import send_email


subject = "CISIA CENT-S Monitor - Gmail Test"

body = (
    "Gmail notification system is working!\n\n"
    "This is a test email from your CISIA CENT-S Monitor.\n\n"
    "If you received this message, Gmail SMTP is configured correctly."
)

print("Starting Gmail test...")

send_email(subject, body)

print("Gmail test completed successfully.")
