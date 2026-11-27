"""glamour URL Configuration — serves both API and frontend pages."""

from pathlib import Path
from django.contrib import admin
from django.urls import path, include, re_path
from django.views.generic import TemplateView
from django.views.static import serve
from django.conf import settings
from django.http import Http404


def serve_media(request, path):
    """Serve media from writable MEDIA_ROOT first, then bundled media directory."""
    primary = Path(settings.MEDIA_ROOT) / path
    if primary.is_file():
        return serve(request, path, document_root=settings.MEDIA_ROOT)
    bundled = getattr(settings, 'BUNDLED_MEDIA_ROOT', None)
    if bundled and (Path(bundled) / path).is_file():
        return serve(request, path, document_root=bundled)
    raise Http404('Media file not found')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('makeup.urls')),
    path('api/users/', include('users.urls')),

    # Frontend pages served by Django
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('camera/', TemplateView.as_view(template_name='camera.html'), name='camera'),
    path('database/', TemplateView.as_view(template_name='database.html'), name='database'),
    re_path(r'^media/(?P<path>.*)$', serve_media, name='serve-media'),
]
