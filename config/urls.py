from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('i18n/', include('django.conf.urls.i18n')),
    path('accounts/', include('accounts.urls')),
    path('equipment/', include('equipment.urls')),
    path('bookings/', include('bookings.urls')),
    path('', include('main_app.urls')),
]

# هذا السطر هو الذي يجعل Django يعرض الصور في المتصفح
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
