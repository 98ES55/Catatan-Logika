# M-01: Pembagian Tagihan Patungan dengan Pembulatan Adil

## Ringkasan Masalah
Membagi total tagihan (termasuk pajak/biaya layanan) ke beberapa orang agar nominal tiap bagian berupa bilangan bulat dan jumlah totalnya tetap pas[span_13](start_span)[span_13](end_span).
- **Input:** `total_tagihan`, `jumlah_orang`, `mode_sisa` (`"rata_ke_awal"` atau `"pemberi_pertama"`)[span_14](start_span)[span_14](end_span)
- **Output:** Daftar nominal per orang yang jumlahnya sama dengan total tagihan terbulatkan[span_15](start_span)[span_15](end_span)

## Langkah Logika
1. Validasi `jumlah_orang > 0` dan `total_tagihan > 0`[span_16](start_span)[span_16](end_span).
2. Bulatkan `total_tagihan` menjadi bilangan bulat (`total_bulat`)[span_17](start_span)[span_17](end_span)[span_18](start_span)[span_18](end_span).
3. Hitung `bagian_dasar` dan `sisa` pembagian[span_19](start_span)[span_19](end_span)[span_20](start_span)[span_20](end_span).
4. Alokasikan `sisa` sesuai `mode_sisa`[span_21](start_span)[span_21](end_span)[span_22](start_span)[span_22](end_span).
5. Kembalikan daftar hasil[span_23](start_span)[span_23](end_span).

## Pseudocode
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

## Edge Case
- `jumlah_orang <= 0` atau bukan integer -> ditolak[span_24](start_span)[span_24](end_span)[span_25](start_span)[span_25](end_span)[span_26](start_span)[span_26](end_span).
- `total_tagihan <= 0` -> ditolak[span_27](start_span)[span_27](end_span)[span_28](start_span)[span_28](end_span)[span_29](start_span)[span_29](end_span).
- Pembulatan ke puluhan/ratusan sebelum dibagi mengubah total yang dikumpulkan[span_30](start_span)[span_30](end_span)[span_31](start_span)[span_31](end_span).
