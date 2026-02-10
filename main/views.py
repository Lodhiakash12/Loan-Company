from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
import openpyxl
from .models import LoanApplication


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def services(request):
    return render(request, 'services.html')


def contact(request):
    return render(request, 'contact.html')


def apply_loan(request):
    if request.method == 'POST':
        LoanApplication.objects.create(
            full_name=request.POST.get('full_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            loan_amount=request.POST.get('loan_amount'),
            loan_purpose=request.POST.get('loan_purpose')
        )
        messages.success(request, "Application submitted successfully! Our team will contact you within 24 hours.")
        return redirect('apply')

    return render(request, 'apply.html')


def export_applications(request):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Loan Applications"

    ws.append(["Name", "Email", "Phone", "Amount ($)", "Purpose", "Status", "Date"])

    applications = LoanApplication.objects.all()

    for app in applications:
        ws.append([
            app.full_name,
            app.email,
            app.phone,
            app.loan_amount,
            app.loan_purpose,
            app.status,
            app.created_at.strftime("%Y-%m-%d")
        ])

    response = HttpResponse(
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = 'attachment; filename=loan_applications.xlsx'
    wb.save(response)
    return response
