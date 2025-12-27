from django.shortcuts import render, redirect
from django.utils import timezone
from .models import Pasien


def home(request):
    hari_ini = timezone.now().date()

    pasien_list = Pasien.objects.filter(
        tanggal=hari_ini,
        status='menunggu'
    ).order_by('waktu_daftar')

    current = Pasien.objects.filter(
        tanggal=hari_ini,
        status='dipanggil'
    ).first()

    return render(request, 'antrian/home.html', {
        'pasien_list': pasien_list,
        'current': current
    })


def enqueue_pasien(request):
    if request.method == 'POST':
        nama = request.POST.get('nama')

        if nama:
            hari_ini = timezone.now().date()

            pasien_terakhir = Pasien.objects.filter(
                tanggal=hari_ini
            ).order_by('-waktu_daftar').first()

            if pasien_terakhir and pasien_terakhir.nomor_antrian:
                nomor_terakhir = int(pasien_terakhir.nomor_antrian[1:])
                nomor_baru = nomor_terakhir + 1
            else:
                nomor_baru = 1

            nomor_antrian = f"A{nomor_baru:02d}"

            Pasien.objects.create(
                nama=nama,
                nomor_antrian=nomor_antrian
            )

        return redirect('home')

    return render(request, 'antrian/enqueue.html')


def dequeue_pasien(request):
    pasien = Pasien.objects.filter(status='menunggu').order_by('waktu_daftar').first()

    if pasien:
        Pasien.objects.filter(status='dipanggil').update(status='selesai')
        pasien.status = 'dipanggil'
        pasien.save()

    return redirect('home')

def refresh_antrian(request):
    hari_ini = timezone.now().date()

    Pasien.objects.filter(tanggal=hari_ini).delete()

    return redirect('home')


def laporan(request):
    data = Pasien.objects.all().order_by('-tanggal', 'waktu_daftar')
    return render(request, 'antrian/laporan.html', {
        'data': data
    })

def selesai_hari_ini(request):
    hari_ini = timezone.now().date()

    Pasien.objects.filter(
        tanggal=hari_ini,
        status='dipanggil'
    ).update(status='selesai')

    return redirect('laporan')

from django.utils import timezone

def hapus_laporan_hari_ini(request):
    if request.method == 'POST':
        hari_ini = timezone.now().date()
        Pasien.objects.filter(tanggal=hari_ini).delete()

    return redirect('laporan')

