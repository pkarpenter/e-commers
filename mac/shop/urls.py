from django.urls import path
from . import views

urlpatterns = [
    path("index", views.shop, name="index"),
    path("about/", views.about, name="AboutUs"),
]