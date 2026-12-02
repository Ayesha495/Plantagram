from django.contrib import admin
from django.urls import include, path

from users.urls import account_urlpatterns, auth_urlpatterns

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("core.urls")),
    path("api/auth/", include(auth_urlpatterns)),
    path("api/", include(account_urlpatterns)),
    path("api/plants/", include("plants.urls")),
]
