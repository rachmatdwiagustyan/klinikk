from django.contrib import admin
from .models import Pasien

@admin.register(Pasien)
class PasienAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama', 'waktu_daftar', 'status')
    list_filter = ('status',)
    ordering = ('waktu_daftar',)
