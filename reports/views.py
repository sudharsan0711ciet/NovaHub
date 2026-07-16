from django.shortcuts import render
from resources.models import Resource
from borrow.models import Borrow
from datetime import date


def report_list(request):

    search = request.GET.get("search", "")
    category = request.GET.get("category", "")
    status = request.GET.get("status", "")

    resources = Resource.objects.all()
    borrows = Borrow.objects.all()

    if search:
        resources = resources.filter(name__icontains=search)
        borrows = borrows.filter(resource__name__icontains=search)

    if category:
        resources = resources.filter(category=category)
        borrows = borrows.filter(resource__category=category)

    if status:
        borrows = borrows.filter(status=status)

    categories = Resource.objects.values_list(
        "category",
        flat=True
    ).distinct()

    context = {

        "resources": resources,
        "borrows": borrows,

        "categories": categories,

        "search": search,
        "selected_category": category,
        "selected_status": status,

        "total_resources": Resource.objects.count(),

        "available_resources": Resource.objects.filter(
            available__gt=0
        ).count(),

        "borrowed_resources": Borrow.objects.filter(
            status="Approved"
        ).count(),

        "returned_resources": Borrow.objects.filter(
            status="Returned"
        ).count(),

        "pending_requests": Borrow.objects.filter(
            status="Pending"
        ).count(),

        "rejected_requests": Borrow.objects.filter(
            status="Rejected"
        ).count(),

        "overdue_resources": Borrow.objects.filter(
            status="Approved",
            return_date__lt=date.today()
        ).count(),
    }

    return render(
        request,
        "reports/report_list.html",
        context
    )