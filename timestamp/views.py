# zzlog_app/views.py
from django.http import HttpResponse
from django.shortcuts import render
from django import forms
from django.shortcuts import redirect
from .models import Word
from .forms import WordForm


# def home(request):
#     return HttpResponse("<h1>Hello World from zzlog_app! 🚀</h1>")


class TimeForm(forms.Form):
    time = forms.CharField(label="Time", max_length=100)


def time_view(request):
    if request.method == "POST":
        form = TimeForm(request.POST)
        if form.is_valid():
            value = form.cleaned_data["time"]
            return HttpResponse(f"You entered: {value}")
    else:
        form = TimeForm()

    return render(request, "timestamp/form.html", {"form": form})


def index(request):
    if request.method == "POST":
        form = WordForm(request.POST)
        if form.is_valid():
            Word.objects.create(text=form.cleaned_data["text"])
            return redirect("index")
    else:
        form = WordForm()

    words = Word.objects.all().order_by("id")
    return render(request, "timestamp/index.html", {"form": form, "words": words})
