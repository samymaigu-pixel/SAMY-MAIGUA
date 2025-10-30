from fastapi import FastAPI, Form, BackgroundTasks
from enviar_gmail import enviar_informacion_gmail

app = FastAPI()

@app.post("/enviar_correo_info/")
async def enviar_correo_info(
    background_tasks: BackgroundTasks,
    to_email: str = Form(...),
    subject: str = Form(...),
    message: str = Form(...)
):
    """
    Endpoint para enviar la tabla de reportes por correo.
    """
    background_tasks.add_task(enviar_informacion_gmail, to_email, subject, message)
    return {"mensaje": f"Correo enviado a {to_email} correctamente 🚀"}
