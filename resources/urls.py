from django.urls import path
from .views import (
    resource_list,
    add_resource,
    edit_resource,
    delete_resource,
)

urlpatterns = [
    path("", resource_list, name="resource_list"),
    path("add/", add_resource, name="add_resource"),
    path("edit/<int:id>/", edit_resource, name="edit_resource"),
    path("delete/<int:id>/", delete_resource, name="delete_resource"),
]