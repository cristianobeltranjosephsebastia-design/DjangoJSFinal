import os
import matplotlib.pyplot as plt
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from PyPDF2 import PdfReader, PdfWriter
from django.conf import settings

def create_encrypted_pdf(user):
    # Rutas
    temp_pdf = os.path.join(settings.MEDIA_ROOT, f"temp_{user.id}.pdf")
    graph_path = os.path.join(settings.MEDIA_ROOT, f"graph_{user.id}.png")
    output_pdf = os.path.join(settings.MEDIA_ROOT, f"encrypted_{user.id}.pdf")


    plt.figure()
    plt.plot([1, 2, 3, 4], [10, 25, 5, 30])  
    plt.title("Gráfico del Usuario")
    plt.savefig(graph_path)
    plt.close()

    c = canvas.Canvas(temp_pdf, pagesize=letter)
    c.setFont("Helvetica", 14)
    c.drawString(100, 750, f"PDF para: {user.name}")
    c.drawString(100, 730, "Este PDF está encriptado con tu clave personal.")


    c.drawImage(graph_path, 100, 450, width=400, height=250)

    c.showPage()
    c.save()

    # 3. ENCRIPTAR PDF
    reader = PdfReader(temp_pdf)
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    writer.encrypt(user.pdf_password)

    with open(output_pdf, "wb") as f:
        writer.write(f)

    # Eliminar archivo temporal
    os.remove(temp_pdf)
    os.remove(graph_path)

    return output_pdf
