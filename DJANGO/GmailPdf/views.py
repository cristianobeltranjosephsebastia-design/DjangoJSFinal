from django.http import JsonResponse, HttpResponse
from django.core.mail import EmailMessage
from api.models import User
from GmailPdf.Utils.pdfgenerator import create_encrypted_pdf
from .models import PdfReport

# PARA GENERAR PDF NORMAL
from reportlab.pdfgen import canvas


def send_pdf(request, id):
    try:
        user = User.objects.get(id=id)
    except User.DoesNotExist:
        return JsonResponse({"error": "User not found"}, status=404)

    if not user.pdf_password:
        return JsonResponse({"error": "User has no PDF password"}, status=400)

    # GENERAR PDF
    encrypted_pdf_path = create_encrypted_pdf(user)

    # ENVIAR EMAIL
    try:
        email = EmailMessage(
            subject="Tu PDF encriptado",
            body="Adjunto encontrarás tu PDF encriptado con tu clave personal.",
            from_email="tu_correo@gmail.com",
            to=[user.email]
        )
        email.attach_file(encrypted_pdf_path)
        email.send()
    except Exception as e:
        return JsonResponse({"error": f"Email error: {e}"})

    return JsonResponse({"success": "PDF enviado correctamente"})


def generate_pdf(request, id):

    # GENERAR PDF EN LA RESPUESTA
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="reporte_{id}.pdf"'

    p = canvas.Canvas(response)
    p.drawString(100, 750, f"PDF generado para el usuario ID: {id}")
    p.showPage()
    p.save()

    # REGISTRAR PDF GENERADO EN LA BD
    PdfReport.objects.create(user_id=id)

    return response

#http://127.0.0.1:8000/send-pdf/1/
