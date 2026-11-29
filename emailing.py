import smtplib
from email.message import EmailMessage
import filetype


PASSWORD = "password"
SENDER = "e-mail"
RECEIVER = "e-mail.com"

def send_email(image_path):
    print("send_email function started")
    email_message = EmailMessage()
    email_message['Subject'] = "New customer showed up!"
    email_message.set_content("hey we just saw a new customer")

    with open(image_path, "rb") as file:
        content = file.read()
    kind = filetype.guess(content)
    image_subtype = kind.extension if kind else "jpeg"

    email_message.add_attachment(content, maintype="image", subtype=image_subtype)

    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(SENDER, PASSWORD)
    gmail.sendmail(SENDER, RECEIVER, email_message.as_string())
    gmail.quit()
    print("send_email function ended")

if __name__ == '__main__':
    send_email(image_path="")