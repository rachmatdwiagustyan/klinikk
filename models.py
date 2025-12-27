from django.db import models

class Pasien(models.Model):
    nama = models.CharField(max_length=100)
    nomor_antrian = models.CharField(max_length=5, blank=True)
    tanggal = models.DateField(auto_now_add=True)
    waktu_daftar = models.DateTimeField(auto_now_add=True)
    waktu_dipanggil = models.TimeField(null=True, blank=True)
    status = models.CharField(max_length=20, default='menunggu')


    def __str__(self):
        return f"{self.nomor_antrian} - {self.nama}"
