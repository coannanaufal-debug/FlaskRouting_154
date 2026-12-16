# FlaskRouting_154

Web Form dengan Flask — perbaikan `app.route()` agar file HTML dirender oleh Flask.

## Identitas

- Nama: COANNA NAUFAL RABBANI
- NIM: 20250140154

## Perubahan

- `html.html` dipindah ke `templates/html.html` dan dirender dengan `render_template()`.
- `action` form memakai `{{ url_for('login') }}`.
- Route `/` menampilkan form; `/login` memproses POST/GET; GET tanpa nama menampilkan form dengan validasi.
- UI login sederhana berupa card dengan CSS di `static/style.css`.

## Menjalankan

```bash
pip install -r requirements.txt
python pp.py
```

Buka http://127.0.0.1:5000/

## Struktur

- `pp.py` — aplikasi Flask
- `templates/html.html` — form login (template Jinja)
- `static/style.css` — tampilan card login
- `screenshots/` — bukti eksekusi
- `FlaskRouting_Naufal_154.pdf` — laporan tugas
