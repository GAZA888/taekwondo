from django.db import models

class DaftarJuara(models.Model):
    MEDALI_CHOICES = [
        ('Emas', 'Medali Emas (Juara 1)'),
        ('Perak', 'Medali Perak (Juara 2)'),
        ('Perunggu', 'Medali Perunggu (Juara 3)'),
        ('Juara Umum', 'Piala Juara Umum'),
    ]
    judul_prestasi = models.CharField(max_length=200)
    nama_kejuaraan = models.CharField(max_length=200)
    medali = models.CharField(max_length=30, choices=MEDALI_CHOICES, default='Emas')
    keterangan = models.TextField(blank=True)
    foto = models.ImageField(upload_to='juara/')
    tanggal = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.judul_prestasi} - {self.nama_kejuaraan}"

class JadwalLatihan(models.Model):
    KATEGORI_CHOICES = [
        ('kyorugi', 'Kyorugi & Teknik'),
        ('fisik', 'Fisik & Speed'),
        ('poomsae', 'Poomsae & Dasar'),
        ('recovery', 'Rest & Recovery'),
    ]
    hari = models.CharField(max_length=50)
    materi = models.CharField(max_length=150)
    jam = models.CharField(max_length=50, default="16.00 - 18.00 WIB")
    kategori = models.CharField(max_length=20, choices=KATEGORI_CHOICES, default='kyorugi')
    intensitas = models.IntegerField(default=85)

    def __str__(self):
        return f"{self.hari} - {self.materi}"

class StatistikDojang(models.Model):
    jumlah_atlet = models.CharField(max_length=20, default="150+")
    keterangan_atlet = models.CharField(max_length=150, default="Atlet aktif dari sabuk putih hingga sabuk hitam (Dan).")

    def __str__(self):
        return f"Total Atlet: {self.jumlah_atlet}"

class FAQ(models.Model):
    pertanyaan = models.CharField(max_length=255)
    jawaban = models.TextField()

    def __str__(self):
        return self.pertanyaan

class PesanMasuk(models.Model):
    nama = models.CharField(max_length=100)
    pesan = models.TextField()
    tanggal = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pesan dari {self.nama}"