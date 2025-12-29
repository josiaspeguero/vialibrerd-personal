import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from modules.config import EMAIL_SENDER, EMAIL_PASSWORD, EMAIL_RECIPIENT

def send_speeding_alert(vehicle_id, speed, location):
    try:
        subject = f"ALERTA DE VELOCIDAD - Vehículo ID {vehicle_id}"
        
        body = f"""
        ALERTA DE INFRACCIÓN DE TRÁFICO
        --------------------------------
        ID Vehículo: {vehicle_id}
        Velocidad Detectada: {speed:.2f} km/h
        Límite de Velocidad: 40 km/h
        Ubicación: {location}
        
        Se ha detectado que este vehículo excede el límite de velocidad permitido.
        """

        msg = MIMEMultipart()
        msg['From'] = EMAIL_SENDER
        msg['To'] = EMAIL_RECIPIENT
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        text = msg.as_string()
        server.sendmail(EMAIL_SENDER, EMAIL_RECIPIENT, text)
        server.quit()
        
        print(f"Correo de alerta enviado para vehículo {vehicle_id}")
        
    except Exception as e:
        print(f"Error al enviar correo: {str(e)}")
