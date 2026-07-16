from django.urls import path
from . import views

urlpatterns = [
    path("", views.borrow_list, name="borrow_list"),
    path("add/", views.add_borrow, name="add_borrow"),

    path("approve/<int:id>/", views.approve_borrow, name="approve_borrow"),
    path("reject/<int:id>/", views.reject_borrow, name="reject_borrow"),
    path("return/<int:id>/", views.return_borrow, name="return_borrow"),
]