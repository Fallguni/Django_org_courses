from django.contrib import admin
from django.urls import path, include   # 👈 added include here
from django.http import HttpResponse 

urlpatterns = [
    path('', lambda request: HttpResponse("<h2>✅ Django backend is running successfully!</h2><p>Go to <a href='/api/'>/api/</a> to view your endpoints.</p>")),
    path('admin/', admin.site.urls),    # Admin panel URL
    path('api/', include('core.urls')), # All API endpoints (from your core app)
]
