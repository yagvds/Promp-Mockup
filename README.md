# Prompt Jersey Mockup

Aplikasi Streamlit sederhana untuk membuat prompt mockup jersey profesional.

Project ini dibuat terpisah dari aplikasi sebelumnya. Fokusnya adalah alur yang lebih simpel seperti tools mockup jersey: upload jersey, pilih jenis olahraga, pilih tampilan mockup, atur detail jersey, lalu copy prompt.

## File Project

```text
prompt_jersey_mockup/
|-- app.py
|-- requirements.txt
`-- README.md
```

## Fitur

- Upload jersey utama.
- Upload opsional logo team, logo apparel, sponsor, patch kiri, dan patch kanan.
- Pilihan jenis olahraga.
- Pilihan tampilan mockup: dipakai model, kursi stadion, locker room, digantung, flat lay, detail close-up, studio katalog, dan dipegang tangan.
- Setting tampak depan/belakang, lengan, fitting, gender/potongan, rasio, angle, kerah, dan lighting.
- Generate prompt realistis natural seperti photoshoot asli.
- Tombol Copy Hasil Prompt.

## Cara Menjalankan di Windows

Install Python dari:

https://www.python.org/downloads/

Saat install, centang **Add python.exe to PATH**.

Masuk ke folder project:

```bash
cd prompt_jersey_mockup
```

Buat virtual environment:

```bash
python -m venv venv
```

Aktifkan venv di CMD:

```bash
venv\Scripts\activate
```

Atau aktifkan venv di PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install kebutuhan:

```bash
pip install -r requirements.txt
```

Jalankan aplikasi:

```bash
streamlit run app.py
```

Buka alamat yang muncul, biasanya:

```text
http://localhost:8501
```

## Catatan Penting

Aplikasi ini tidak generate gambar langsung. Aplikasi ini membuat prompt yang bisa dipakai di ChatGPT atau image generator.

Jika Anda upload jersey, logo, sponsor, atau patch di aplikasi ini, upload juga file yang sama ke image generator saat memakai prompt.
