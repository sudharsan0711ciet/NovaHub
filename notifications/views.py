from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Notification


@login_required
def notification_list(request):

    notifications = Notification.objects.filter(
        user=request.user
    ).order_by("-created_at")

    return render(
        request,
        "notifications/notification_list.html",
        {
            "notifications": notifications,
        },
    )


@login_required
def add_notification(request):

    if request.method == "POST":

        title = request.POST.get("title")
        message = request.POST.get("message")

        if title and message:

            Notification.objects.create(
                user=request.user,
                title=title,
                message=message,
            )

        return redirect("notification_list")

    return render(
        request,
        "notifications/add_notification.html",
    )


@login_required
def mark_as_read(request, id):

    notification = get_object_or_404(
        Notification,
        id=id,
        user=request.user,
    )

    notification.is_read = True
    notification.save()

    return redirect("notification_list")


@login_required
def delete_notification(request, id):

    notification = get_object_or_404(
        Notification,
        id=id,
        user=request.user,
    )

    notification.delete()

    return redirect("notification_list")