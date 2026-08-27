# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding
Jaya Jaya Institut merupakan institusi pendidikan tinggi yang telah berdiri sejak tahun 2000 dengan reputasi yang sangat baik. Namun, masalah besar yang sedang dihadapi oleh institusi ini adalah tingginya tingkat *dropout* (putus studi) mahasiswa. Tingginya angka *dropout* menyebabkan dampak negatif tidak hanya bagi reputasi Jaya Jaya Institut tetapi juga terhadap pendapatan institusi serta masa depan para siswa. Oleh karena itu, diperlukan strategi proaktif untuk memitigasi hal ini dengan mendeteksi sedini mungkin mahasiswa-mahasiswa yang berisiko mengalami *dropout*.

### Permasalahan Bisnis
- Faktor-faktor apa saja yang paling memengaruhi keputusan seorang mahasiswa untuk melakukan *dropout*?
- Bagaimana cara memprediksi apakah seorang mahasiswa berisiko tinggi untuk *dropout* berdasarkan data akademis dan demografis mereka?

### Cakupan Proyek
- Mengidentifikasi faktor utama atau indikator awal penyebab *dropout* mahasiswa (seperti nilai semester atau status pembayaran biaya kuliah).
- Mengembangkan model *machine learning* (Random Forest Classifier) yang akurat untuk mengklasifikasi status akhir mahasiswa (*Dropout* atau *Graduate*).
- Membuat *dashboard* interaktif visualisasi data untuk mempermudah pemangku kepentingan memantau tren akademik.

### Persiapan

Sumber data: [Predict students' dropout and academic success](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/data.csv)

Setup environment:
```bash
# Menyiapkan virtual environment (jika menggunakan conda/venv)
# conda create --name main-ds python=3.9
# conda activate main-ds

# Install semua library yang dibutuhkan
pip install -r requirements.txt
```

## Business Dashboard
Dashboard bisnis telah dibuat menggunakan Looker Studio untuk menampilkan sebaran mahasiswa yang *dropout* serta hubungannya dengan variabel-variabel krusial seperti pelunasan biaya kuliah (*Tuition_fees_up_to_date*) dan jumlah unit kurikuler yang lulus (*Curricular_units_approved*). 
Dari dashboard ini, stakeholder dapat memantau secara langsung persentase kelulusan dan mengidentifikasi area yang membutuhkan intervensi.

**Tautan Dashboard Looker Studio:** [Live Dashboard Jaya Jaya Institut](https://datastudio.google.com/reporting/1de53c00-9a09-43de-8fc4-d7eb25faa35b)

## Menjalankan Sistem Machine Learning
Prototipe sistem machine learning menggunakan Streamlit, yang memuat formulir prediksi interaktif untuk memprediksi apakah seorang mahasiswa rentan *dropout* berdasarkan beberapa fitur.

**Tautan Prototipe Streamlit Cloud:** [Tautan Prototype Streamlit (Isi setelah deploy)]([https://streamlit.io/cloud](https://edutech-classifier-bfhrnmp7tumewgmqdrgp4d.streamlit.app/)  
*(Catatan: Silakan deploy aplikasi ke Streamlit Cloud dan ganti tautan di atas)*

Untuk menjalankan prototipe secara lokal di komputer:
```bash
streamlit run app.py
```

## Conclusion
Berdasarkan hasil pemodelan menggunakan *Random Forest Classifier* (setelah membuang kelas *Enrolled* yang merupakan kelas transisi), model berhasil memperoleh nilai **Accuracy** yang sangat baik yaitu sekitar **91.6%**. Sebagian besar mahasiswa kelompok *Dropout* maupun *Graduate* dapat diprediksi dan diklasifikasikan dengan akurat karena algoritma Random Forest handal dalam memetakan fitur-fitur penting. Variabel seperti nilai semester 1 & 2 serta pelunasan biaya kuliah merupakan indikator paling signifikan dalam menentukan kelulusan siswa.

### Rekomendasi Action Items
Berdasarkan hasil analisis dan model prediksi, berikut rekomendasi bagi Jaya Jaya Institut:
- **Intervensi Finansial Awal:** Data menunjukkan mahasiswa yang menunggak biaya kuliah rentan untuk *dropout*. Institusi dapat mengidentifikasi grup ini lebih awal dan menawarkan rencana pembayaran yang lebih fleksibel, atau program bantuan/beasiswa.
- **Monitoring Akademik Sejak Dini:** Penurunan atau rendahnya nilai (*grade*) dan *curricular units approved* pada dua semester pertama adalah tanda bahaya utama. Institusi perlu membentuk sistem *Early Warning* yang memanggil siswa secara proaktif ke pembimbing akademik jika mereka tidak memenuhi standar nilai sejak semester 1.
