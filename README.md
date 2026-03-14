# Sistem Pelacakan Alumni

## Deskripsi
Sistem Pelacakan Alumni merupakan aplikasi berbasis web yang digunakan oleh admin kampus untuk melakukan pelacakan keberadaan alumni melalui berbagai sumber publik seperti media sosial dan mesin pencari. Sistem ini membantu admin dalam mengidentifikasi aktivitas alumni setelah lulus, seperti tempat kerja, bidang profesi, atau aktivitas akademik.

Proses pelacakan dilakukan dengan menghasilkan query pencarian otomatis berdasarkan nama alumni. Admin kemudian dapat membuka hasil pencarian melalui beberapa platform seperti LinkedIn, Google, Instagram, dan Facebook. Setelah menemukan informasi yang relevan, admin dapat melakukan verifikasi manual untuk memastikan kecocokan data alumni.

---

## Fitur Sistem

- Menambahkan data alumni
- Menampilkan daftar alumni
- Melakukan pelacakan alumni
- Tombol pencarian otomatis ke media sosial
- Verifikasi manual hasil pelacakan
- Penyimpanan status pelacakan alumni

---

## Teknologi yang Digunakan

- Python
- Flask
- SQLite
- HTML
- CSS

---

## Cara Menjalankan Aplikasi

1. Clone repository


---

## Use Case Sistem

1. Admin menambahkan data alumni
2. Sistem menyimpan data alumni ke database
3. Admin menjalankan proses pelacakan alumni
4. Sistem menghasilkan query pencarian media sosial
5. Admin membuka hasil pencarian
6. Admin melakukan verifikasi manual
7. Sistem memperbarui status alumni

---

## Pengujian Sistem

Pengujian dilakukan untuk memastikan setiap fungsi pada sistem berjalan dengan baik.

| No | Fitur | Langkah Pengujian | Hasil yang Diharapkan | Hasil |
|----|------|------------------|----------------------|------|
| 1 | Tambah Alumni | Admin mengisi form dan menyimpan data | Data alumni tersimpan di database | Berhasil |
| 2 | Tampilkan Data Alumni | Sistem menampilkan daftar alumni | Data alumni muncul pada tabel | Berhasil |
| 3 | Lacak Alumni | Admin menekan tombol lacak | Status alumni berubah menjadi "Sudah Dilacak" | Berhasil |
| 4 | Pencarian Media Sosial | Admin menekan tombol LinkedIn / Google | Halaman pencarian terbuka di browser | Berhasil |
| 5 | Verifikasi Alumni | Admin menekan tombol verifikasi | Status alumni berubah menjadi "Terverifikasi" | Berhasil |

---

## Kesimpulan

Sistem Pelacakan Alumni berhasil membantu admin dalam melakukan pencarian informasi alumni melalui berbagai sumber publik. Dengan adanya fitur pencarian media sosial dan verifikasi manual, proses pelacakan alumni dapat dilakukan dengan lebih mudah dan terstruktur.