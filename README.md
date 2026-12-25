# model-penyebaran-karhutla

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Bencana%20%26%20Kebencanaan-F97316?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Model penyebaran kebakaran hutan/lahan dengan cellular automata 8-neighbor yang dipengaruhi bahan bakar, angin, dan kemiringan lereng.

![Preview model-penyebaran-karhutla](assets/preview.png)

## Struktur Proyek

```
model-penyebaran-karhutla/
├── .gitignore
├── README.md
├── fire_spread.png
├── requirements.txt
├── configs/
│   ├── ignition_points.json
├── data/
│   ├── terrain_wind.npz
├── src/
│   ├── cellular_automata.py
│   ├── simulation_viz.py
│   ├── wind_slope_factor.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/simulation_viz.py
```

Titik awal api diatur di `configs/ignition_points.json`; hasil render tersimpan di `fire_spread.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
