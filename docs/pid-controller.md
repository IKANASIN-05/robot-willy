# PID Controller

PID Controller merupakan metode pengendalian yang menggunakan tiga komponen:

1. Proportional (P): memberikan respons berdasarkan nilai error saat ini.
2. Integral (I): mengakumulasi error dari waktu ke waktu.
3. Derivative (D): merespons perubahan error.

## Perhitungan

Output PID dihitung dari penjumlahan komponen P, I, dan D.

## Implementasi

Program PID dibuat menggunakan Python pada file `src/pid_controller/pid.py`.

Pengujian dilakukan menggunakan Pytest.
