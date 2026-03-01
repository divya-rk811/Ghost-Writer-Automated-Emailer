import smtplib
from email.message import EmailMessage

def send_personalized_email(user_email, user_pwd, recipient_name, recipient_email):
    msg = EmailMessage()
    msg['Subject'] = f"Hello {recipient_name}, let's connect!"
    msg['From'] = user_email
    msg['To'] = recipient_email
    
    # Custom message body
    content = f"Hi {recipient_name},\n\nI saw your profile and wanted to reach out regarding the Python role."
    msg.set_content(content)

    try:
        # Note: For Gmail, you'd need an 'App Password'
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(user_email, user_pwd)
            smtp.send_message(msg)
            print(f"✅ Email sent to {recipient_name}")
    except Exception as e:
        print(f"❌ Failed: {e}")

if __name__ == "__main__":
    # Example usage (don't hardcode real passwords here!)
    send_personalized_email("your-email@gmail.com", "your-app-password", "Rahul", "target@example.com")
