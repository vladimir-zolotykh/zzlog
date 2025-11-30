# zzlog_app/views.py
from django.shortcuts import render, redirect
from django.utils import timezone
from .models import PeeLog


def home(request):
    if request.method == "POST":
        PeeLog.objects.create()  # timestamp auto_now_add
        return redirect("home")

    logs = PeeLog.objects.all().order_by("-timestamp")
    return render(request, "timestamp/index.html", {"logs": logs})
