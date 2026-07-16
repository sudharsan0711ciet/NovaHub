from django.shortcuts import render, redirect, get_object_or_404
from .models import Category


def category_list(request):

    categories = Category.objects.all()

    return render(
        request,
        "categories/category_list.html",
        {
            "categories": categories,
        },
    )


def add_category(request):

    if request.method == "POST":

        name = request.POST.get("name")
        description = request.POST.get("description")

        if name:

            Category.objects.create(
                name=name,
                description=description,
            )

        return redirect("category_list")

    return render(
        request,
        "categories/add_category.html",
    )


def edit_category(request, pk):

    category = get_object_or_404(Category, pk=pk)

    if request.method == "POST":

        category.name = request.POST.get("name")
        category.description = request.POST.get("description")

        category.save()

        return redirect("category_list")

    return render(
        request,
        "categories/edit_category.html",
        {
            "category": category,
        },
    )


def delete_category(request, pk):

    category = get_object_or_404(Category, pk=pk)

    category.delete()

    return redirect("category_list")