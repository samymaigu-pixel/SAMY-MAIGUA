from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import base64

def enviar_informacion_gmail(to_email: str, subject: str, message_html: str):
    """
    Envía un correo con contenido HTML usando Gmail API.
    """
    # Cargar token de Gmail
    creds = Credentials.from_authorized_user_file("token.json")
    service = build("gmail", "v1", credentials=creds)

    # Crear mensaje MIME
    message = MIMEMultipart()
    message['to'] = to_email
    message['subject'] = subject
    message.attach(MIMEText(message_html, 'html'))

    # Convertir a base64 y enviar
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode()
    body = {"raw": raw_message}
    service.users().messages().send(userId="me", body=body).execute()
