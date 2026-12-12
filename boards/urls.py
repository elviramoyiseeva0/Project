from django.urls import path

from . import views

app_name = "boards"

urlpatterns = [
    path("", views.board_list, name="board_list"),
    path("create/", views.board_create, name="board_create"),
    path("pins/", views.pin_explore, name="pin_explore"),
    path("save/<str:pin_title>/", views.save_pin_to_board, name="save_pin_to_board"),
    path("<str:title>/", views.board_detail, name="board_detail"),
    path("<str:title>/delete/", views.board_delete, name="board_delete"),
    path("<str:title>/remove/<str:pin_title>/", views.remove_pin_from_board, name="remove_pin_from_board"),
]
