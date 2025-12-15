from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import HelpRequest  , Booking
from django.http import JsonResponse
from django.core.mail import send_mail


def index(request):
    return render(request, 'index.html')


def car(request):
    return render(request, 'car.html')

from django.http import JsonResponse
from .models import HelpRequest

def contact(request):
    if request.method == "POST":
        try:
            HelpRequest.objects.create(
                name=request.POST.get("name"),
                email=request.POST.get("email"),
                subject=request.POST.get("subject"),
                message=request.POST.get("message"),
            )
            return JsonResponse(
                {"status": "success", "message": "Message sent successfully!"},
                status=200
            )
        except Exception as e:
            return JsonResponse(
                {"status": "error", "message": str(e)},
                status=500
            )

    return render(request, "contact.html")

def book_now(request):
    if request.method == "POST":
        try:
            Booking.objects.create(
                name=request.POST.get("name"),
                email=request.POST.get("email"),
                phone=request.POST.get("phone"),
                car=request.POST.get("car"),
                pickup_date=request.POST.get("pickup_date"),
                return_date=request.POST.get("return_date"),
                location=request.POST.get("location"),
            )
            return JsonResponse(
                {"status": "success", "message": "Booking confirmed successfully!"},
                status=200
            )
        except Exception as e:
            return JsonResponse(
                {"status": "error", "message": str(e)},
                status=500
            )

    return render(request, "book.html")