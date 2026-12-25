# model-penyebaran-karhutla

Model penyebaran kebakaran hutan/lahan dengan cellular automata 8-neighbor yang dipengaruhi bahan bakar, angin, dan kemiringan lereng.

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
