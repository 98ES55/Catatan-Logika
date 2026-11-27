from datetime import datetime


def jam_ke_menit(waktu: str) -> int:
    """Mengonversi string jam 'HH:MM' menjadi total menit dari tengah malam."""
    try:
        dt = datetime.strptime(waktu, "%H:%M")
    except ValueError as exc:
        raise ValueError(f"Format waktu tidak valid: '{waktu}'. Gunakan format HH:MM.") from exc
    return dt.hour * 60 + dt.minute


def deteksi_bentrok_jadwal(
    jadwal_baru: list[str],
    daftar_jadwal: list[list[str]],
) -> dict[str, object]:
    """
    Memeriksa apakah jadwal_baru tumpang tindih dengan daftar_jadwal.
    Mengembalikan dict berisi status 'bentrok' (bool) dan 'jadwal_bentrok' (list).
    """
    if len(jadwal_baru) != 2:
        raise ValueError("jadwal_baru harus berisi tepat 2 elemen [mulai, selesai].")

    mulai_baru = jam_ke_menit(jadwal_baru[0])
    selesai_baru = jam_ke_menit(jadwal_baru[1])

    # Tolak jika waktu mulai >= waktu selesai
    if mulai_baru >= selesai_baru:
        raise ValueError("Waktu mulai jadwal_baru harus lebih kecil dari waktu selesai.")

    jadwal_bentrok: list[list[str]] = []

    for slot in daftar_jadwal:
        if not isinstance(slot, list) or len(slot) != 2:
            raise ValueError("Setiap item daftar_jadwal harus berupa pasangan [mulai, selesai].")

        mulai_slot = jam_ke_menit(slot[0])
        selesai_slot = jam_ke_menit(slot[1])

        if mulai_slot >= selesai_slot:
            raise ValueError("Terdapat jadwal tidak valid: waktu mulai >= waktu selesai.")

        # Tumpang tindih terjadi jika mulai_baru < selesai_slot DAN selesai_baru > mulai_slot
        if mulai_baru < selesai_slot and selesai_baru > mulai_slot:
            jadwal_bentrok.append([slot[0], slot[1]])

    return {
        "bentrok": len(jadwal_bentrok) > 0,
        "jadwal_bentrok": jadwal_bentrok,
    }


# --- Contoh Penggunaan ---
if __name__ == "__main__":
    daftar = [["08:00", "09:00"], ["10:00", "11:00"], ["13:00", "14:00"]]
    hasil = deteksi_bentrok_jadwal(["09:30", "10:30"], daftar)
    print(hasil)
    # Output: {'bentrok': True, 'jadwal_bentrok': [['10:00', '11:00']]}
