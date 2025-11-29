# zzlog_app/views.py
from django.http import HttpResponse


def home(request):
    return HttpResponse("<h1>Hello World from zzlog_app! 🚀</h1>")
