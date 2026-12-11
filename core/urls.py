from django.urls import path

from .views import health, home, catalog, go_home

app_name = "core"
urlpatterns = [
    path("", home, name="home"),
    path("catalog/", catalog, name="catalog"),
    path("health/", health, name="health"),
    path("go-home/", go_home, name="go_home"),
]
