from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include, re_path
from client.views import home
from django.views.static import serve
from django.conf.urls import handler404, handler500, handler403, handler400
from django.shortcuts import render


def custom_404_view(request, exception):
    return render(request, 'main/404.html', status=404)

def custom_500_view(request):
    return render(request, 'main/500.html', status=500)

handler404 = custom_404_view
handler500 = custom_500_view


urlpatterns = [
    # path('admin_django/', admin.site.urls),
    path('admin_django/', admin.site.urls),
    path('', include('client.urls')),
    path('user/', include('user.urls')),
    path('', home, name='home'),
    path('admin/', include('dashboard.urls')),
    path('summernote/', include('django_summernote.urls')),
    path('recrutement/', include('recrutement.urls')),
    re_path(r'^media/(?P<path>.*)$',serve,{'document_root':settings.MEDIA_ROOT}),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
