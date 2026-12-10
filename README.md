# Kota Kecil 3D

Model kota kecil low-poly, dibuat dengan [Sculta](https://github.com/wrong-nebula/sculta) (paket npm `sculta-3d@0.4.6`) dan ditampilkan dengan three.js.

- `index.html` : penampil web (aktifkan GitHub Pages untuk membukanya)
- `kota.glb`   : model 3D
- `kota.py`    : generator, menghasilkan `kota.sculta`

Membuat ulang model:

    python3 kota.py
    npx sculta-3d@0.4.6 eval --scene --out kota.glb kota.sculta
