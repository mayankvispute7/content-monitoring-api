from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line tells Django: "Send all blank/root web requests to our monitor app"
    path('', include('monitor.urls')), 
]