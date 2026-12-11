from django.http import JsonResponse
from django.shortcuts import render, redirect


# Create your views here.
def health(request):
    return JsonResponse(
        {
            "status": "ok",
            "service": "studyloop",
        }
    )


def home(request):
    return render(request, "core/home.html")


def catalog(request):
    return render(request, "core/catalog.html")


def handler404(request, exception):
    return render(request, "core/404.html", status=404)


def handler500(request):
    return render(request, "core/500.html", status=500)

def go_home(request):
    return redirect("core:home")