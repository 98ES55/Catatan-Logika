# M-01: Pembagian Tagihan Patungan dengan Pembulatan Adil

## Ringkasan Masalah
Membagi total tagihan (termasuk pajak/biaya layanan) ke beberapa orang agar nominal tiap bagian berupa bilangan bulat dan jumlah totalnya tetap pas.
- **Input:** `total_tagihan`, `jumlah_orang`, `mode_sisa` (`"rata_ke_awal"` atau `"pemberi_pertama"`)
- **Output:** Daftar nominal per orang yang jumlahnya sama dengan total tagihan terbulatkan.

## Langkah Logika
1. Validasi `jumlah_orang > 0` dan `total_tagihan > 0`
2. Bulatkan `total_tagihan` menjadi bilangan bulat (`total_bulat`).
3. Hitung `bagian_dasar` dan `sisa` pembagian[span_5](start_span)[span_5](end_span).
4. Alokasikan `sisa` sesuai `mode_sisa`
5. Kembalikan daftar hasil.

## Pseudocode
```text
FUNCTION bagi_tagihan_patungan(total_tagihan, jumlah_orang, mode_sisa = "rata_ke_awal"):
    IF jumlah_orang <= 0 OR NOT IS_INT(jumlah_orang):
        THROW ValueError("Jumlah orang harus berupa bilangan bulat lebih dari 0.")
    END IF

    IF total_tagihan <= 0:
        THROW ValueError("Total tagihan harus lebih besar dari 0.")
    END IF

    total_bulat = ROUND(total_tagihan)
    bagian_dasar = total_bulat // jumlah_orang
    sisa = total_bulat - (bagian_dasar * jumlah_orang)

    hasil = LIST berisi [bagian_dasar] diulang sebanyak jumlah_orang

    IF sisa > 0:
        IF mode_sisa == "pemberi_pertama":
            hasil[0] = hasil[0] + sisa
        ELSE IF mode_sisa == "rata_ke_awal":
            FOR i = 0 TO sisa - 1:
                hasil[i] = hasil[i] + 1
            END FOR
        ELSE:
            THROW ValueError("Mode sisa tidak valid.")
        END IF
    END IF

    RETURN hasil
END FUNCTION
```

## Edge Case
- `jumlah_orang <= 0` atau bukan integer -> ditolak
- `total_tagihan <= 0` -> ditolak.
- Pembulatan ke puluhan/ratusan sebelum dibagi mengubah total yang dikumpulkan.