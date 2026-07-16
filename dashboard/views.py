from django.shortcuts import render
from resources.models import Resource
from borrow.models import Borrow
from accounts.models import CustomUser


def dashboard(request):
    context = {
        "resource_count": Resource.objects.count(),
        "user_count": CustomUser.objects.count(),
        "borrow_count": Borrow.objects.count(),
        "approved_count": Borrow.objects.filter(status="Approved").count(),
    }

    return render(request, "dashboard/dashboard.html", context)