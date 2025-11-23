import smtplib
import os

from dotenv import load_dotenv

load_dotenv()

from email.message import EmailMessage

def send_email(email_body):
    """ Send an email """
    user_email = os.getenv("GMAIL_USER")
    password = os.getenv("GMAIL_APP_PASSWORD")
    receivers = [receiver for receiver in os.getenv("GMAIL_RECEIVERS").split(',')]

    gmail = None

    try:
        # Build message
        email_message = EmailMessage()
        email_message['Subject'] = "Daily German A2 Lesson"
        email_message['From'] = user_email
        email_message['To'] = ','.join(receivers)

        # Add HTML body
        email_message.add_alternative(email_body, subtype='html')

        # Connect to Gmail STMP
        gmail = smtplib.SMTP('smtp.gmail.com', 587)
        gmail.ehlo()
        gmail.starttls()

        try:
            # Login
            gmail.login(user_email, password)
        except smtplib.SMTPAuthenticationError:
            print('Authentication error, try you Gmail app password')

        gmail.send_message(email_message)
        print("Email sent")

    except smtplib.SMTPConnectError:
        print('Could not connect to SMTP server')
    except smtplib.SMTPServerDisconnected:
        print('Sever unexpectedly disconnected')
    except smtplib.SMTPRecipientsRefused:
        print('All Recipients addresses were refused')
    except smtplib.SMTPException as smtp_exception:
        print(f'SMTP exception occurred {smtp_exception}')
    except Exception as unknown_exception:
        print(f'Unknown exception occurred {unknown_exception}')

    finally:
        if gmail is not None:
            try:
                gmail.quit()
            except:
                pass