from django.shortcuts import render
from django.core.mail import EmailMessage
from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse
from django.conf import settings
import os

def upload_pdf(request):
    if request.method == 'POST' and request.FILES.get('pdf_file'):
        pdf_file = request.FILES['pdf_file']
        fs = FileSystemStorage()
        filename = fs.save(pdf_file.name, pdf_file)
        uploaded_file_path = fs.path(filename)

        # Create email with attachment
        email = EmailMessage(
            subject='New PDF Uploaded',
            body='A new PDF file has been uploaded.',
            from_email=settings.EMAIL_HOST_USER,  # sender
            to=['sanij0579@gmail.com'],          # 👈 Replace with your email
        )
        email.attach_file(uploaded_file_path)
        email.send()

        return HttpResponse('PDF uploaded and emailed successfully.')

    return render(request, 'upload.html')