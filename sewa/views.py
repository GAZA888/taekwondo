from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import DaftarJuara, JadwalLatihan, StatistikDojang, FAQ, PesanMasuk

def beranda(request):
    if request.method == 'POST':
        nama = request.POST.get('nama')
        pesan = request.POST.get('pesan')
        if nama and pesan:
            PesanMasuk.objects.create(nama=nama, pesan=pesan)
            messages.success(request, f'Pesan dari {nama} berhasil terkirim ke Dojang!')
        return redirect('beranda')

    statistik = StatistikDojang.objects.first()
    context = {
        'statistik': statistik,
        'juara_list': DaftarJuara.objects.order_by('-id')[:6],
        'jadwal_list': JadwalLatihan.objects.all(),
        'faq_list': FAQ.objects.all()[:4],
    }
    return render(request, 'sewa/beranda.html', context)

def tentang(request):
    jadwal_list = JadwalLatihan.objects.all()
    juara_list = DaftarJuara.objects.order_by('-id')
    return render(request, 'sewa/tentang.html', {'jadwal_list': jadwal_list, 'juara_list': juara_list})

def faq(request):
    faq_list = FAQ.objects.all()
    return render(request, 'sewa/faq.html', {'faq_list': faq_list})

def kontak(request):
    return render(request, 'sewa/kontak.html')

def login_admin(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('dashboard_admin')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            messages.success(request, f'Selamat datang kembali, Admin {user.username}!')
            return redirect('dashboard_admin')
        else:
            messages.error(request, 'Username atau password salah, atau akun bukan Admin.')

    return render(request, 'sewa/login.html')

def logout_admin(request):
    logout(request)
    messages.success(request, 'Anda telah keluar dari mode Admin.')
    return redirect('beranda')

@login_required(login_url='login_admin')
def dashboard_admin(request):
    if not request.user.is_staff:
        return redirect('beranda')

    statistik, _ = StatistikDojang.objects.get_or_create(id=1)

    if request.method == 'POST':
        aksi = request.POST.get('aksi')
        if aksi == 'update_statistik':
            statistik.jumlah_atlet = request.POST.get('jumlah_atlet')
            statistik.keterangan_atlet = request.POST.get('keterangan_atlet')
            statistik.save()
            messages.success(request, 'Angka statistik atlet berhasil diperbarui!')
        elif aksi == 'tambah_juara':
            foto_file = request.FILES.get('foto')
            if foto_file:
                DaftarJuara.objects.create(
                    judul_prestasi=request.POST.get('judul_prestasi'),
                    nama_kejuaraan=request.POST.get('nama_kejuaraan'),
                    medali=request.POST.get('medali', 'Emas'),
                    keterangan=request.POST.get('keterangan', ''),
                    foto=foto_file
                )
                messages.success(request, 'Foto & Daftar Juara berhasil dipublikasikan!')
            else:
                messages.error(request, 'Harap pilih file foto juara terlebih dahulu.')
        elif aksi == 'tambah_jadwal':
            JadwalLatihan.objects.create(
                hari=request.POST.get('hari'),
                materi=request.POST.get('materi'),
                jam=request.POST.get('jam'),
                kategori=request.POST.get('kategori', 'kyorugi'),
                intensitas=int(request.POST.get('intensitas', 85))
            )
            messages.success(request, 'Jadwal latihan berhasil ditambahkan!')
        elif aksi == 'tambah_faq':
            FAQ.objects.create(
                pertanyaan=request.POST.get('pertanyaan'),
                jawaban=request.POST.get('jawaban')
            )
            messages.success(request, 'FAQ baru berhasil ditambahkan!')
        return redirect('dashboard_admin')

    context = {
        'statistik': statistik,
        'juara_list': DaftarJuara.objects.order_by('-id'),
        'jadwal_list': JadwalLatihan.objects.all(),
        'faq_list': FAQ.objects.all(),
        'pesan_list': PesanMasuk.objects.order_by('-tanggal'),
    }
    return render(request, 'sewa/dashboard_admin.html', context)

@login_required(login_url='login_admin')
def hapus_data(request, tipe, id):
    if not request.user.is_staff:
        return redirect('beranda')

    if tipe == 'juara':
        obj = get_object_or_404(DaftarJuara, id=id)
        if obj.foto:
            obj.foto.delete(save=False)
        obj.delete()
    elif tipe == 'jadwal':
        get_object_or_404(JadwalLatihan, id=id).delete()
    elif tipe == 'faq':
        get_object_or_404(FAQ, id=id).delete()
    elif tipe == 'pesan':
        get_object_or_404(PesanMasuk, id=id).delete()

    messages.success(request, 'Data berhasil dihapus.')
    return redirect('dashboard_admin')