import smtplib
import os
import re
import json

from dotenv import load_dotenv

load_dotenv()

from email.message import EmailMessage

def __extract_json(content):
    """ Extract JSON data from content"""
    match = re.search(r'\{.*\}', content, re.DOTALL)

    if not match:
        raise ValueError("No JSON object found")

    return json.loads(match.group(0))


def germen_lesson_to_html(content):
    """ Generate HTML content from content"""

    # Extract response content to a JSON to generate html parser
    data = __extract_json(content)

    rule = data['grammar']['rule']
    description = data['grammar']['description']
    example = data['grammar']['example']

    vocab_rows = ""
    for row in data['vocabulary']:
        word = row.get('word', "")
        article = row.get('article', "")
        simple_past = row.get('simple_past', "")
        past_participle = row.get('past_participle', "")
        sinhala_meaning = row.get('sinhala_meaning', "")

        vocab_rows += f"""
        <tr>
            <td>{word}</td>
            <td>{article}</td>
            <td>{simple_past}</td>
            <td>{past_participle}</td>
            <td>{sinhala_meaning}</td>
        </tr>
        """

    html = f"""
    <DOCTYPE html>
    <html lang="en">
    <body>
        <h1> {rule} </h1>
        <p><strong> Description: {description} </string></p>
        <p><strong> Ex: {example} </strong></p>
        
        <h2> Vocabulary 10 Words </h2>
        <table border="1" cellspacing="0" cellpadding="6" >
            <tr>
                <th>Word</th>
                <th>Article</th>
                <th>Simple Past</th>
                <th>Past Participle</th>
                <th>Sinhala Meaning</th>
            </tr>
            {vocab_rows}
        </table>
        
    </body>
    </html>
    """

    return html


def send_email(email_template):
    """ Send an email """
    sender_email = os.getenv("GMAIL_SENDER")
    print(os.environ.get("GMAIL_SENDER"))
    password = os.getenv("GMAIL_APP_PASSWORD")
    receivers = [receiver for receiver in os.getenv("GMAIL_RECEIVERS").split(',')]

    gmail = None

    try:
        # Build message
        email_message = EmailMessage()
        email_message['Subject'] = "Daily German A2 Lesson"
        email_message['From'] = sender_email
        email_message['To'] = ','.join(receivers)

        # Add HTML body
        email_message.add_alternative(email_template, subtype='html')

        # Connect to Gmail STMP
        gmail = smtplib.SMTP('smtp.gmail.com', 587)
        gmail.ehlo()
        gmail.starttls()

        try:
            # Login
            gmail.login(sender_email, password)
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