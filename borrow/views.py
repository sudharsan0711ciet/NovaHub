from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Borrow
from .forms import BorrowForm


def borrow_list(request):

    borrows = Borrow.objects.select_related(
        "user",
        "resource"
    ).order_by("-borrow_date")

    return render(
        request,
        "borrow/borrow_list.html",
        {
            "borrows": borrows
        }
    )


def add_borrow(request):

    if request.method == "POST":

        form = BorrowForm(request.POST)

        if form.is_valid():

            borrow = form.save(commit=False)

            borrow.user = request.user

            borrow.status = "Pending"

            borrow.save()

            messages.success(
                request,
                "Borrow request submitted successfully."
            )

            return redirect("/borrow/")

    else:

        form = BorrowForm()

    return render(
        request,
        "borrow/add_borrow.html",
        {
            "form": form
        }
    )


def approve_borrow(request, id):

    borrow = get_object_or_404(Borrow, id=id)

    if borrow.status != "Pending":

        messages.warning(
            request,
            "This request has already been processed."
        )

        return redirect("/borrow/")

    if borrow.resource.available <= 0:

        messages.error(
            request,
            "Resource is out of stock."
        )

        return redirect("/borrow/")

    borrow.status = "Approved"

    borrow.resource.available -= 1

    borrow.resource.save()

    borrow.save()

    messages.success(
        request,
        "Borrow request approved."
    )

    return redirect("/borrow/")


def reject_borrow(request, id):

    borrow = get_object_or_404(Borrow, id=id)

    if borrow.status == "Pending":

        borrow.status = "Rejected"

        borrow.save()

        messages.success(
            request,
            "Borrow request rejected."
        )

    return redirect("/borrow/")


def return_borrow(request, id):

    borrow = get_object_or_404(Borrow, id=id)

    if borrow.status == "Approved":

        borrow.status = "Returned"

        borrow.resource.available += 1

        borrow.resource.save()

        borrow.save()

        messages.success(
            request,
            "Resource returned successfully."
        )

    return redirect("/borrow/")