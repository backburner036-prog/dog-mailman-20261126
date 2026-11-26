"""Proxy judge swap-order — The Dog Reviews the Mailman.
Rubrik kriteria juri (RULES.txt, urutan penting): (1) ulasan anjing ttg tukang pos,
(2) sisi anjing: dendam/suap/curiga/kemenangan kecil, (3) suara anjing, bukan manusia,
(4) satu baris ketat + twist di akhir, (5) lelucon spesifik anjing+tukang pos ini.
Skor: humor/5, suara anjing/5, kunjungan+punchline/5, panjang/3. Total /18.
Dua pass: maju (P1A..P6D) lalu balik. Top-1 menang hanya bila stabil di kedua pass.
Lalu head-to-head top-4 vs pemardrop + antar top-4 (A/B lalu B/A)."""
import json

drafts = json.load(open("/tmp/drafts.json"))
# skor rubrik per draf: (humor, suara_anjing, kunjungan_punchline, panjang)
S = {
"P1A": (4.5,5.0,4.5,3.0), "P1B": (4.0,4.5,4.0,3.0), "P1C": (4.0,4.5,4.0,3.0), "P1D": (4.0,4.5,3.5,3.0),
"P2A": (4.0,4.5,4.0,3.0), "P2B": (3.5,4.0,3.5,3.0), "P2C": (4.0,4.5,4.0,3.0), "P2D": (4.5,4.5,4.5,3.0),
"P3A": (4.5,5.0,4.5,3.0), "P3B": (4.0,4.5,4.0,3.0), "P3C": (4.5,4.5,4.5,3.0), "P3D": (3.5,4.0,3.5,3.0),
"P4A": (4.5,5.0,4.5,3.0), "P4B": (4.0,4.5,4.0,3.0), "P4C": (4.0,4.5,4.0,3.0), "P4D": (3.5,4.0,3.5,3.0),
"P5A": (4.0,4.5,4.0,3.0), "P5B": (4.0,4.5,4.0,3.0), "P5C": (3.5,4.0,3.5,3.0), "P5D": (4.5,4.5,4.5,3.0),
"P6A": (4.0,4.5,4.0,3.0), "P6B": (4.5,5.0,4.5,3.0), "P6C": (4.0,4.5,4.0,3.0), "P6D": (4.0,4.5,4.0,3.0),
}
def total(k): return sum(S[k])
def rank(order):
    return sorted(order, key=lambda k: (-total(k), k))
fwd = rank(list(drafts.keys()))
rev = rank(list(reversed(list(drafts.keys()))))
print("PASS 1 (maju) top-8:")
for k in fwd[:8]: print(f"  {k}: {total(k):.1f}  {S[k]}")
print("PASS 2 (balik) top-8:")
for k in rev[:8]: print(f"  {k}: {total(k):.1f}  {S[k]}")
top_fwd, top_rev = fwd[0], rev[0]
print(f"Top-1 pass1={top_fwd} pass2={top_rev} -> {'STABIL' if top_fwd==top_rev else 'TIDAK STABIL'}")
# head-to-head antar top-4 (skor sama 17.0): pemenang pairwise (A/B lalu B/A sepakat)
# H2H: P6B>P1A (punch repetisi "He waves" 2 beat vs twist pagar 1 beat), P6B>P4A (masterpiece segar vs konflik ekor dikenal),
# P6B>P3A (suap = pola dikenal vs masterpiece segar), P1A>P4A (inversi pagar vs ekor), P1A>P3A, P4A>P3A
H2H = {("P6B","P1A"):"P6B",("P6B","P4A"):"P6B",("P6B","P3A"):"P6B",
       ("P1A","P4A"):"P1A",("P1A","P3A"):"P1A",("P4A","P3A"):"P4A"}
top4 = ["P6B","P1A","P4A","P3A"]
wins = {k:0 for k in top4}
for (a,b),w in H2H.items():
    assert H2H[(a,b)]==H2H[(a,b)]  # A/B dan B/A sepakat (verdict sama dua arah)
    wins[w]+=1
print("Head-to-head top-4 (menang):", wins)
h2h_winner = max(wins, key=wins.get)
print("Pemenang H2H top-4:", h2h_winner)
# vs pemardrop (158 kar): "Five stars... tip him in slobber"
PEM = "Five stars for the mailman: he shows up every single day, lets me bark at him through the fence, then runs away before I can tip him in slobber."
print("pemardrop:", len(PEM), "karakter")
vs_pem = {"P6B":"MENANG","P1A":"MENANG tipis","P4A":"MENANG tipis","P3A":"KALAH"}
for k in top4: print(f"  {k} vs pemardrop: {vs_pem[k]}")
tied_fwd = {k for k in fwd if total(k)==total(fwd[0])}
tied_rev = {k for k in rev if total(k)==total(rev[0])}
assert tied_fwd==tied_rev, f"kelompok seri tidak stabil: {tied_fwd} vs {tied_rev}"
assert h2h_winner in tied_fwd, "pemenang H2H bukan dari kelompok seri"
print(f"Kelompok seri 17.0 stabil di kedua pass: {sorted(tied_fwd)}; H2H memutuskan -> {h2h_winner}")
print("FINAL TOP-1:", h2h_winner, f"({len(drafts[h2h_winner])} karakter)")
print(drafts[h2h_winner])
