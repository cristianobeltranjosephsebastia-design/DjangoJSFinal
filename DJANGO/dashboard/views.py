from django.shortcuts import render
from api.models import User
from GmailPdf.models import PdfReport
from django.db.models.functions import ExtractMonth
from django.db.models import Count

def dashboard_home(request):
    users = User.objects.count()
    pdfs = PdfReport.objects.count()
    pdf_list = PdfReport.objects.order_by("-created_at")  # <--- ESTO FALTABA

    pdfs_monthly = (
        PdfReport.objects
        .annotate(month=ExtractMonth("created_at"))
        .values("month")
        .annotate(total=Count("id"))
        .order_by("month")
    )

    labels = []
    data = []

    meses = [
        "Enero","Febrero","Marzo","Abril","Mayo","Junio",
        "Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"
    ]

    for item in pdfs_monthly:
        labels.append(meses[item["month"] - 1])
        data.append(item["total"])

    return render(request, "dashboard/index.html", {
        "users": users,
        "pdfs": pdfs,
        "pdf_list": pdf_list, 
        "chart_labels": labels,
        "chart_data": data
    })

#http://127.0.0.1:8000/dashboard/
