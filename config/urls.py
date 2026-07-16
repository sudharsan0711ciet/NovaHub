from django.contrib import admin
from django.urls import path, include
from django.urls import include
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("", include("accounts.urls")),
    path("dashboard/", include("dashboard.urls")),
    path("resources/", include("resources.urls")),
    path("categories/", include("categories.urls")),
    path("borrow/", include("borrow.urls")),
    path("notifications/", include("notifications.urls")),
    path("reports/", include("reports.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)