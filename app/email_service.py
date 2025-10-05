from flask_mail import Message
from flask import render_template
from app import mail, app

def send_bug_email(user_email, bug, severity):
    subject = f"🚨 {severity.upper()} BUG ASSIGNED: {bug.title}"
    msg = Message(subject, recipients=[user_email])
    msg.html = render_template('email/bug_assigned.html', bug=bug, severity=severity)
    mail.send(msg)
