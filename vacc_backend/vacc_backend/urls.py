from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django admin panel
    path('admin/', admin.site.urls),

    # Accounts app: only Parent signup/login for now
    path("accounts/", include("accounts.urls")),
]