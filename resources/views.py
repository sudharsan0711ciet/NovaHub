from django.shortcuts import render, redirect, get_object_or_404
from .models import Resource
from .forms import ResourceForm
from categories.models import Category


def resource_list(request):

    query = request.GET.get("q", "")
    category = request.GET.get("category", "")

    resources = Resource.objects.all()

    if query:
        resources = resources.filter(name__icontains=query)

    if category:
        resources = resources.filter(category=category)

    categories = Category.objects.all()

    return render(
        request,
        "resources/resource_list.html",
        {
            "resources": resources,
            "categories": categories,
            "query": query,
            "selected_category": category,
        }
    )


def add_resource(request):

    if request.method == "POST":

        form = ResourceForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect("/resources/")

    else:
        form = ResourceForm()

    return render(
        request,
        "resources/add_resource.html",
        {
            "form": form
        }
    )


def edit_resource(request, id):

    resource = get_object_or_404(Resource, id=id)

    if request.method == "POST":

        form = ResourceForm(
            request.POST,
            request.FILES,
            instance=resource
        )

        if form.is_valid():
            form.save()
            return redirect("/resources/")

    else:
        form = ResourceForm(instance=resource)

    return render(
        request,
        "resources/edit_resource.html",
        {
            "form": form
        }
    )


def delete_resource(request, id):

    resource = get_object_or_404(Resource, id=id)

    resource.delete()

    return redirect("/resources/")