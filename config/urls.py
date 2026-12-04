from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from sewa import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.beranda, name='beranda'),
    path('tentang/', views.tentang, name='tentang'),
    path('faq/', views.faq, name='faq'),
    path('kontak/', views.kontak, name='kontak'),
    path('login/', views.login_admin, name='login_admin'),
    path('logout/', views.logout_admin, name='logout_admin'),
    path('dashboard/', views.dashboard_admin, name='dashboard_admin'),
    path('hapus/<str:tipe>/<int:id>/', views.hapus_data, name='hapus_data'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)