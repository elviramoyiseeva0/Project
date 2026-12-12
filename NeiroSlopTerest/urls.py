from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("pin/<str:title>/", views.pin_detail, name="pin_detail"),
    path("edit/<str:title>/", views.edit_pin, name="edit_pin"),
    path("delete/<str:title>/", views.delete_pin, name="delete_pin"),
]