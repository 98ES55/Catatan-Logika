<?php

declare(strict_types=1);

/**
 * Membagi total tagihan secara adil ke beberapa orang agar totalnya tetap pas.
 *
 * @param int|float $totalTagihan Total tagihan (harus > 0)
 * @param int $jumlahOrang Jumlah orang yang patungan (harus > 0)
 * @param string $modeSisa Mode alokasi sisa: 'pemberi_pertama' atau 'rata_ke_awal'
 * @return array<int, int> Daftar nominal bayar tiap orang
 * @throws InvalidArgumentException Jika input tidak valid atau mode tidak dikenali
 */
function bagiTagihanPatungan(
    int|float $totalTagihan,
    int $jumlahOrang,
    string $modeSisa = 'rata_ke_awal'
): array {
    // Validasi jumlah orang harus positif
    if ($jumlahOrang <= 0) {
        throw new InvalidArgumentException('Jumlah orang harus lebih dari 0.');
    }

    // Validasi total tagihan harus positif
    if ($totalTagihan <= 0) {
        throw new InvalidArgumentException('Total tagihan harus lebih besar dari 0.');
    }

    // Validasi mode alokasi sisa pembulatan
    $modeValid = ['pemberi_pertama', 'rata_ke_awal'];
    if (!in_array($modeSisa, $modeValid, true)) {
        throw new InvalidArgumentException(
            "Mode sisa '{$modeSisa}' tidak valid. Gunakan 'pemberi_pertama' atau 'rata_ke_awal'."
        );
    }

    // Bulatkan ke satuan rupiah penuh agar nominal berupa integer yang konsisten
    $totalBulat = (int) round($totalTagihan);

    // Hitung bagian dasar per orang dan sisa yang belum terbagi
    $bagianDasar = intdiv($totalBulat, $jumlahOrang);
    $sisa = $totalBulat - ($bagianDasar * $jumlahOrang);

    // Isi awal setiap orang dengan bagian dasar yang sama
    $hasil = array_fill(0, $jumlahOrang, $bagianDasar);

    // Alokasikan sisa sesuai mode yang dipilih
    if ($sisa > 0) {
        if ($modeSisa === 'pemberi_pertama') {
            $hasil[0] += $sisa;
        } elseif ($modeSisa === 'rata_ke_awal') {
            for ($i = 0; $i < $sisa; $i++) {
                $hasil[$i] += 1;
            }
        }
    }

    return $hasil;
}

// --- Contoh Penggunaan ---
$contoh1 = bagiTagihanPatungan(155000, 4, 'rata_ke_awal');
echo 'Contoh 1 (155000 / 4): ' . json_encode($contoh1) . ' | Total: ' . array_sum($contoh1) . PHP_EOL;

$contoh2 = bagiTagihanPatungan(155003, 4, 'rata_ke_awal');
echo 'Contoh 2 (155003 / 4, rata_ke_awal): ' . json_encode($contoh2) . ' | Total: ' . array_sum($contoh2) . PHP_EOL;

$contoh3 = bagiTagihanPatungan(155003, 4, 'pemberi_pertama');
echo 'Contoh 3 (155003 / 4, pemberi_pertama): ' . json_encode($contoh3) . ' | Total: ' . array_sum($contoh3) . PHP_EOL;
