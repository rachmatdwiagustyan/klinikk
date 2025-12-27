from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('enqueue/', views.enqueue_pasien, name='enqueue'),
    path('dequeue/', views.dequeue_pasien, name='dequeue'),
    path('laporan/', views.laporan, name='laporan'),
    path('refresh/', views.refresh_antrian, name='refresh'),
    path('selesai/', views.selesai_hari_ini, name='selesai'),
    path('laporan/hapus-hari-ini/', views.hapus_laporan_hari_ini, name='hapus_laporan_hari_ini'),

]
