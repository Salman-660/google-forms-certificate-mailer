import os
import smtplib
from email.message import EmailMessage

class EmailDispatcher:
    def __init__(self, smtp_server, smtp_port, sender_email, sender_password):
        self.server = smtp_server
        self.port = smtp_port
        self.email = sender_email
        self.password = sender_password

    def send_certificate(self, recipient_email, recipient_name, attachment_path):
        """
        Assembles a multipart message payload and transmits it across the SMTP socket.
        """
        msg = EmailMessage()
        msg["Subject"] = f"Certificate of Participation - {recipient_name}"
        msg["From"] = self.email
        msg["To"] = recipient_email
        
        body = (
            f"Dear {recipient_name},\n\n"
            "Thank you for attending our workshop. Your Certificate of Participation "
            "has been successfully processed and is attached to this email.\n\n"
            "Best regards,\n"
            "Workshop Organizing Team"
        )
        msg.set_content(body)
        
        # Read and attach binary PDF stream data safely
        with open(attachment_path, "rb") as f:
            file_data = f.read()
            file_name = os.path.basename(attachment_path)
            
        msg.add_attachment(file_data, maintype="application", subtype="pdf", filename=file_name)
        
        # Open, authenticate, and close socket connection context
        with smtplib.SMTP(self.server, self.port, timeout=15) as server:
            server.starttls()
            server.login(self.email, self.password)
            server.send_message(msg)