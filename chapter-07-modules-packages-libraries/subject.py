from email.message import EmailMessage

note = EmailMessage()
note["Subject"] = "New order"
print(note["Subject"])
print(EmailMessage.__module__)
