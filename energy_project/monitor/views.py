from django.shortcuts import render

from .ml_model import predict_future
from django.http import JsonResponse
from .models import Reading
import random
import datetime

def get_history(request):
    data = list(Reading.objects.all().values())
    return JsonResponse(data, safe=False)

def home(request):
    return JsonResponse({"message": "Energy Monitoring API is running!"})

def forecast(request):
    data = list(Reading.objects.all().values())

    if len(data) < 10:
        return JsonResponse({"error": "Not enough data"})

    result = predict_future(data)

    return JsonResponse(result)

def generate_data():
    return {
        "timestamp": datetime.datetime.now(),
        "voltage": random.randint(210, 240),
        "current": round(random.uniform(0.5, 5.0), 2),
        "power": round(random.uniform(100, 1000), 2)
    }

def get_data(request):
    data = generate_data()
    Reading.objects.create(**data)
    return JsonResponse({"message": "Data stored", "data": data})

def dashboard(request):
    return render(request, 'dashboard.html')