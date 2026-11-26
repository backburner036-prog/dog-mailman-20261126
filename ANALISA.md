# ANALISA — The Dog Reviews the Mailman (26 Nov 2026)

Bounty: `u-motasimfuad-the-dog-reviews-the-mailman-87608f85` · $3,10 USDC (juara 1 $0,95, top 10 dibayar) ·
deadline 26 Nov 2026 22:55 WIB · 4 entri saat screening 15:11 WIB · sponsor Motasim Fuad · kategori Growth · fee GRATIS.
Juri: head-to-head blind, 3 ronde — (1) suara anjingnya, (2) kunjungan tukang posnya, (3) punchline-nya.
Hasil due 18 Des 2026.

## Baris terpilih (top-1, 127 karakter)

> One star. My gate bark is my masterpiece, loud, terrifying, perfect, and he just waves. He waves. At my masterpiece. Every day.

## 24 draf ringkas (6 premis × 4 sudut, semua 120–140 karakter, cap <200)

| Premis | Angle | Isi singkat |
|---|---|---|
| P1 — bintang 1, gagal gigit | A/B/C/D | 3 tahun tak pernah gigit; pagar memihak tukang pos / tahu jangkauan tali / ukur jarak gigit / lari terlatih |
| P2 — paket "dicuri" teras | A/B/C/D | manusia berterima kasih ke pencuri / pencuri terburuk, timing bagus / 300 komplain, semua gonggongan / "I call it a heist" |
| P3 — disuap biskuit | A/B/C/D | jual dendam 3 tahun, "Worth it" / musuh jadi manusia favorit / leluhur malu, biskuit membantu / dendam tak sekuat itu |
| P4 — ekor bergoyang padahal dendam | A/B/C/D | "Traitor tail" / butuh ekor pendendam / "He knows. He always knows." / salahkan ekor |
| P5 — bau tukang pos | A/B/C/D | 1 tukang pos atau 12 anjing berseragam / "sniffed the evidence. Guilty." / "Rude. Very rude." / "very busy dog indeed" |
| P6 — gonggongan gerbang tak ditakuti | A/B/C/D | tuli atau mengejek / **mahakarya dilambai** / gerbang cuma saran / cuma anjing yang serius |

Skor proxy judge (humor/5, suara anjing/5, kunjungan+punch/5, panjang/3; total /18):
seri 17.0 — P1A, P3A, P4A, P6B; 16.5 — P2D, P3C, P5D; 15.5 — sebagian besar sisanya; 14.0 — P2B, P3D, P4D, P5C.
Kelompok seri identik di pass maju dan pass balik (swap-order stabil). Tie-break head-to-head:
P6B 3-0, P1A 2-1, P4A 1-2, P3A 0-3. Detail lengkap di `judge-log.md` + `judge-output.txt`.

## Kenapa top-1 menang — kriteria juri satu per satu

1. **Suara anjingnya (paling penting):** "My gate bark is my masterpiece" — ego wilayah anjing murni:
   gonggongan bukan suara, tapi KARYA. "loud, terrifying, perfect" adalah penilaian anjing atas
   dirinya sendiri. Bukan manusia berkostum bulu; tidak ada kata manusia ("man's best friend", dll).
2. **Kunjungan tukang posnya:** kunjungan harian itu nyata di baris — ia datang, berdiri di gerbang,
   dan merespons dengan lambaian, bukan lari. "Every day" menegaskan rutinitas kunjungan yang
   jadi latar dendam.
3. **Punchline-nya:** dua beat di akhir — pengulangan "He waves. He waves." (lambaian sebagai
   penghinaan) lalu "At my masterpiece." (objek penghinaan = karya hidupnya). Twist di 4 kata
   terakhir, plus "Every day" sebagai stempel bahwa penghinaan ini berulang tiap hari.
4. **Ketat + spesifik (kriteria 4–5 RULES.txt):** 127 karakter, satu baris, lelucon ini hanya
   bekerja untuk anjing ini + tukang pos ini — bukan pun generik yang cocok untuk orang asing
   di pintu mana pun.

## Bedanya dari entri pemardrop — kenapa angle kita menang head-to-head

Entri pemardrop (144 karakter, benchmark terkuat):

> "Five stars for the mailman: he shows up every single day, lets me bark at him through the fence, then runs away before I can tip him in slobber."

- **Nada berlawanan:** pemardrop bintang 5, hangat, anjing memuji tukang pos. Kita bintang 1,
  dendam, harga diri terluka. Di head-to-head blind, juri membandingkan dua rasa yang berbeda —
  kita bukan versi lebih lemah dari dia, kita jalur lain yang sama kuatnya.
- **Punch berbeda jenis:** dia "tip in slobber" (lelucon sensorik satu beat, liur sebagai uang tip).
  Kita "He waves. At my masterpiece." (pengulangan + pembalikan status: mahakarya diperlakukan
  seperti sapaan biasa). Punch kita punya dua beat; beat kedua membingkai ulang seluruh baris.
- **Detail berbeda:** dia pagar + lari; kita gerbang + lambaian + rutinitas harian. Tidak ada
  peniruan pola "five stars… tip in slobber" — format bintang dipakai, isinya dibalik.
- **Suara anjing:** dia suara anjing yang ramah; kita suara anjing yang dendam dan sombong —
  lebih dekat ke kriteria juri no. 2 ("grievance… comes through in the line") dan no. 3
  (prioritas anjing: wilayah, reputasi, gerbang).
- **Panjang:** 127 vs 144 karakter — tie-break bytes menguntungkan kita bila juri seri.
- **Kelemahan yang dihindari:** P3A (suap biskuit, juga bintang 5 positif) KALAH vs pemardrop
  karena satu jalur nada dengannya dan tip liur lebih spesifik — itulah kenapa P3A bukan top-1
  meski skor rubriknya sama 17.0.

## File entri

- `main.py` — TEXT 127 karakter, check_len 1–199, save ke `/output/entry.txt`, assert round-trip.
- `README.md` — dari readme_template requirements (3 badge live, referral `szf4tywk`, tanpa placeholder).
- `LICENSE` — MIT. `.makefun/owner.json` — wallet `8HBA4Tw4AMo2MWvchyRwK9ZnQMSs6se4EAFnpi5Jdhv6`.
- `candidates.txt`, `judge.py`, `judge-output.txt`, `judge-log.md` — bukti proses.
