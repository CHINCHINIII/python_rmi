from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('students/', include('students.urls')),  # Include the students app URLs
    path("", include("students.urls")),
    path("api/", include("students.api_urls")),  # Include the students app API URLs
]
