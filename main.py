"""The Dog Reviews the Mailman — make.fun entry.

Setup: seekor anjing membanggakan gonggongan gerbangnya sebagai
mahakarya — keras, menakutkan, sempurna. Punchline: tukang pos
tidak gentar sama sekali, ia cuma melambaikan tangan. Pengulangan
"He waves" adalah pukulan kedua: bukan cuma tidak takut, ia
menyapa mahakarya itu seperti tetangga biasa. "Every day"
menutupnya — penghinaan ini terjadi setiap hari.

    "One star. My gate bark is my masterpiece, loud, terrifying,
    perfect, and he just waves. He waves. At my masterpiece.
    Every day."

Tiga beat: (1) ulasan bintang 1 + klaim mahakarya — ego anjing;
(2) tukang pos cuma melambaikan tangan — ancaman diabaikan;
(3) pengulangan + "Every day" — luka harga diri yang berulang.
Suara anjing kental: gerbang, gonggongan sebagai karya, dendam
wilayah — bukan manusia berkostum bulu.
"""

TEXT = "One star. My gate bark is my masterpiece, loud, terrifying, perfect, and he just waves. He waves. At my masterpiece. Every day."

# Batas panjang bounty: 1-199 karakter. TEXT dipilih 127 karakter,
# di bawah batas dan di zona target 120-180, karena tie-break juri
# memakai bytes: lebih pendek lebih baik, jadi setiap karakter di
# bawah 200 adalah keunggulan.
MAX_LEN = 199


def check_len(text, lo=1, hi=MAX_LEN):
    """Pastikan panjang teks dalam batas bounty (1-199 karakter)."""
    assert lo <= len(text) <= hi, f"panjang {len(text)} di luar {lo}-{hi}"
    return len(text)


def save_line(text, path="/output/entry.txt"):
    """Tulis teks ke file tanpa newline tambahan."""
    from pathlib import Path

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def main():
    n = check_len(TEXT)
    save_line(TEXT)
    back = open("/output/entry.txt", encoding="utf-8").read()
    assert back == TEXT, "isi file tidak sama persis dengan TEXT"
    print(f"OK: {n} karakter -> /output/entry.txt")


if __name__ == "__main__":
    main()
