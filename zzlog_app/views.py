# zzlog_app/views.py
from django.http import HttpResponse
from django.shortcuts import render
from django import forms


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

    return render(request, "zzlog_app/form.html", {"form": form})
