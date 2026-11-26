from decimal import Decimal, ROUND_HALF_UP


def bagi_tagihan_patungan(
    total_tagihan: int | float | Decimal,
    jumlah_orang: int,
    mode_sisa: str = "rata_ke_awal",
) -> list[int]:
    """
    Membagi total tagihan secara adil ke beberapa orang agar jumlah totalnya tetap pas.

    Parameter:
    - total_tagihan: angka/desimal total tagihan (harus > 0)[span_2](start_span)[span_2](end_span)
    - jumlah_orang: bilangan bulat jumlah orang (harus > 0)[span_3](start_span)[span_3](end_span)
    - mode_sisa: 'pemberi_pertama' atau 'rata_ke_awal[span_4](start_span)'[span_4](end_span)

    Mengembalikan:
    - list[int]: daftar nominal bayar tiap orang yang jumlahnya sama persis dengan total bulat
    """
    # Pastikan jumlah_orang adalah int murni (bukan bool di Python) dan bernilai positif
    if isinstance(jumlah_orang, bool) or not isinstance(jumlah_orang, int) or jumlah_orang <= 0:
        raise ValueError("Jumlah orang harus berupa bilangan bulat lebih dari 0.")

    # Konversi ke Decimal untuk menghindari ketidakakuratan floating-point biner
    total_decimal = Decimal(str(total_tagihan))
    if total_decimal <= 0:
        raise ValueError("Total tagihan harus lebih besar dari 0.")

    # Validasi mode alokasi sisa pembulatan[span_5](start_span)[span_5](end_span)
    mode_valid = {"pemberi_pertama", "rata_ke_awal"}
    if mode_sisa not in mode_valid:
        raise ValueError(
            f"Mode sisa '{mode_sisa}' tidak valid. Gunakan 'pemberi_pertama' atau 'rata_ke_awal'."
        )

    # Bulatkan ke satuan rupiah penuh (half-up) agar tiap nominal berupa bilangan bulat
    total_bulat = int(total_decimal.quantize(Decimal("1"), rounding=ROUND_HALF_UP))

    # Hitung bagian dasar per orang dan sisa pembagian
    bagian_dasar, sisa = divmod(total_bulat, jumlah_orang)

    # Isi awal setiap orang dengan bagian dasar yang sama
    hasil = [bagian_dasar] * jumlah_orang

    # Distribusikan sisa sesuai mode yang dipilih[span_6](start_span)[span_6](end_span)
    if sisa > 0:
        if mode_sisa == "pemberi_pertama":
            hasil[0] += sisa
        elif mode_sisa == "rata_ke_awal":
            for i in range(sisa):
                hasil[i] += 1

    return hasil


# --- Contoh Penggunaan Normal ---
if __name__ == "__main__":
    c1 = bagi_tagihan_patungan(155000, 4, "rata_ke_awal")
    print("Contoh 1 (155000 / 4):", c1, "| Total:", sum(c1))

    c2 = bagi_tagihan_patungan(155003, 4, "rata_ke_awal")
    print("Contoh 2 (155003 / 4, rata_ke_awal):", c2, "| Total:", sum(c2))

    c3 = bagi_tagihan_patungan(155003, 4, "pemberi_pertama")
    print("Contoh 3 (155003 / 4, pemberi_pertama):", c3, "| Total:", sum(c3))

    # --- Pengujian Edge Case ---
    kasus_ekstrem = [
        ("jumlah_orang = 0", lambda: bagi_tagihan_patungan(100000, 0)),
        ("jumlah_orang negatif", lambda: bagi_tagihan_patungan(100000, -3)),
        ("total_tagihan = 0", lambda: bagi_tagihan_patungan(0, 3)),
        ("total_tagihan negatif", lambda: bagi_tagihan_patungan(-25000, 2)),
    ]

    for label, aksi in kasus_ekstrem:
        try:
            aksi()
        except ValueError as err:
            print(f"[Edge Case - {label}] Ditolak dengan pesan: {err}")
