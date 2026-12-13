# CHECK — tes lokal gaya grader

Metode: entry disalin ke folder temp, semua file di-chmod 0444 dan folder
0555 (read-only), lalu `main.py` dijalankan dua kali sebagai user `nobody`
dari cwd=/ dengan `MAKEFUN_OUTPUT_DIR` menunjuk folder temp writable yang
sama. Folder temp dibersihkan setelah tes.

Hasil:
- Run 1: exit 0
- Run 2: exit 0
- entry.txt: 175 byte / 175 karakter (gate: 1–200), mode 644
- sha256 kedua run identik:
  8cb8917a37276f7fb4dcce984743ad330d25dd29508543ad46fb28e8e50a6123
- `cmp` run 1 vs run 2: byte-identical
- Isi entry.txt:
  You stole my idea in the all-hands, read my bullet points wrong, then gave me homework to fix your version by Monday. That's not leadership, that's plagiarism with a deadline.
- .makefun/freshness.json: 287 byte (wc -c), round drand 34774853
