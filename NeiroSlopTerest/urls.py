from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("delete/<int:id>/", views.delete_pin, name="delete_pin"),
    path("edit/<int:id>/", views.edit_pin, name="edit_pin"),
]