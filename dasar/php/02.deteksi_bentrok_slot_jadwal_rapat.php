<?php

declare(strict_types=1);

/**
 * Mengonversi format jam "HH:MM" menjadi jumlah menit sejak tengah malam.
 */
function jamKeMenitPhp(string $waktu): int
{
    if (!preg_match('/^(?:[01]\d|2[0-3]):[0-5]\d$/', $waktu)) {
        throw new InvalidArgumentException("Format waktu tidak valid: '{$waktu}'. Gunakan HH:MM.");
    }

    [$jam, $menit] = explode(':', $waktu);
    return ((int) $jam * 60) + (int) $menit;
}

/**
 * Mendeteksi bentrok slot jadwal baru terhadap daftar jadwal yang sudah ada.
 *
 * @param array{0: string, 1: string} $jadwalBaru
 * @param array<int, array{0: string, 1: string}> $daftarJadwal
 * @return array{bentrok: bool, jadwal_bentrok: array<int, array{0: string, 1: string}>}
 */
function deteksiBentrokJadwal(array $jadwalBaru, array $daftarJadwal): array
{
    if (count($jadwalBaru) !== 2) {
        throw new InvalidArgumentException('jadwal_baru harus berisi tepat 2 elemen [mulai, selesai].');
    }

    $mulaiBaru = jamKeMenitPhp($jadwalBaru[0]);
    $selesaiBaru = jamKeMenitPhp($jadwalBaru[1]);

    // Waktu mulai harus lebih awal dari waktu selesai
    if ($mulaiBaru >= $selesaiBaru) {
        throw new InvalidArgumentException('Waktu mulai jadwal_baru harus lebih kecil dari waktu selesai.');
    }

    $jadwalBentrok = [];

    foreach ($daftarJadwal as $slot) {
        if (!is_array($slot) || count($slot) !== 2) {
            throw new InvalidArgumentException('Setiap item daftar_jadwal harus berupa pasangan [mulai, selesai].');
        }

        $mulaiSlot = jamKeMenitPhp($slot[0]);
        $selesaiSlot = jamKeMenitPhp($slot[1]);

        if ($mulaiSlot >= $selesaiSlot) {
            throw new InvalidArgumentException('Terdapat slot tidak valid pada daftar_jadwal: mulai >= selesai.');
        }

        // Cek tumpang tindih interval
        if ($mulaiBaru < $selesaiSlot && $selesaiBaru > $mulaiSlot) {
            $jadwalBentrok[] = [$slot[0], $slot[1]];
        }
    }

    return [
        'bentrok' => count($jadwalBentrok) > 0,
        'jadwal_bentrok' => $jadwalBentrok,
    ];
}

// --- Contoh Penggunaan ---
$daftar = [
    ['08:00', '09:00'],
    ['10:00', '11:00'],
    ['13:00', '14:00'],
];

$hasil = deteksiBentrokJadwal(['09:30', '10:30'], $daftar);
echo json_encode($hasil) . PHP_EOL;
// Output: {"bentrok":true,"jadwal_bentrok":[["10:00","11:00"]]}
