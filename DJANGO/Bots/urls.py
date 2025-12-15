"""
URL configuration for Bots project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from WhatsappBot.views import whatsapp_webhook
from GmailPdf.views import send_pdf

urlpatterns = [
    path('admin/', admin.site.urls),

    # Telegram (colocar un prefijo para no bloquear rutas)
    path('telegram/', include('TelegramBot.urls')),

    # Whatsapp
    path('whatsapp/', whatsapp_webhook, name="whatsapp_webhook"),

    # API 
    path('api/', include('api.urls')),

    # Gmail PDF
    path('gmailpdf/', include('GmailPdf.urls')),

    # Botón del dashboard
    path('send-pdf/<int:id>/', send_pdf, name="send_pdf"),

    # Dashboard
    path('dashboard/', include('dashboard.urls')),
]
