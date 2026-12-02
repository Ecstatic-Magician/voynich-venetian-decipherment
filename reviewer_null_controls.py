import collections, os, re
from collections import Counter
import numpy as np
import pandas as pd

ZL3B_PATH = os.path.join("data", "ZL3b.txt")
MAP_PATH  = os.path.join("data", "folio_quire_scribe_map.csv")
DICT_PATH = "voynich_venetian_dictionary_master_all_tokens.csv"

def norm_119b(tok):
    t = re.sub(r"[^a-zA-Z0-9']", "", tok)
    t = re.sub(r"[tpkf]", "G", t)
    t = re.sub(r"e+", "e", t)
    t = re.sub(r"i+", "i", t)
    t = t.replace("a", "o")
    return t

df = pd.read_csv(DICT_PATH)
df_l1 = df[df["Confidence_Layer"] == "Layer_1_Bootstrap_Verified"]
l1_it = dict(zip(df_l1["Voynich_119B"], df_l1["Venetian_Northern_Italian"].str.lower()))

df_map = pd.read_csv(MAP_PATH)
sec_col = [c for c in df_map.columns if "sec" in c.lower()][0]
fol_col = [c for c in df_map.columns if "fol" in c.lower()][0]
sec_map = dict(zip(df_map[fol_col].str.strip(), df_map[sec_col].str.strip()))

para_lines, para_secs = [], []
with open(ZL3B_PATH, encoding="utf-8", errors="ignore") as f:
    for ln in f:
        m = re.match(r"<(f\w+)\.\d+,([^>]+)>\s+(.*)", ln)
        if not m:
            continue
        fol, tag, raw = m.groups()
        if "P" not in tag:
            continue
        t = re.sub(r"<[^>]*>", "", raw)
        t = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", t)
        t = re.sub(r"\{[^}]*\}", "", t)
        t = t.replace("-", " ").replace("=", " ").replace(",", " ").replace(".", " ")
        ws = [norm_119b(w) for w in re.sub(r"[^a-z ]", "", t).split() if norm_119b(w)]
        if len(ws) >= 3:
            fm = re.match(r"f\d+[rv]", fol)
            base_fol = fm.group(0) if fm else fol
            para_lines.append(ws)
            para_secs.append(sec_map.get(base_fol, "H"))

# 1. Frequency-Matched Out-of-Sample H+P Transfer Control (1,000 permutations)
hp_lines = [l for l, s in zip(para_lines, para_secs) if s in {"H", "P"}]
hp_lens = np.array([len(l) for l in hp_lines], dtype=float)
hp_hits = np.array([sum(1 for t in l if t in l1_it) for l in hp_lines], dtype=float)
obs_rho = np.corrcoef(hp_lens, hp_hits / hp_lens)[0, 1]

tok_freq = Counter(t for l in para_lines for t in l)
vocab_sorted = [w for w, _ in tok_freq.most_common()]
l1_ranks = [vocab_sorted.index(w) for w in l1_it if w in tok_freq]

rng = np.random.default_rng(2026)
freq_null_rhos = []
for _ in range(1000):
    # Pick random tokens within +/- 25 rank positions of each real Layer-1 token
    rand_set = set()
    for rk in l1_ranks:
        lo = max(0, rk - 25)
        hi = min(len(vocab_sorted) - 1, rk + 25)
        rand_set.add(vocab_sorted[int(rng.integers(lo, hi + 1))])
    nh = np.array([sum(1 for t in l if t in rand_set) for l in hp_lines], dtype=float)
    freq_null_rhos.append(np.corrcoef(hp_lens, nh / hp_lens)[0, 1])

freq_null_rhos = np.array(freq_null_rhos)
z_freq = (obs_rho - freq_null_rhos.mean()) / (freq_null_rhos.std() + 1e-9)
p_freq = (np.sum(freq_null_rhos >= obs_rho) + 1) / 1001

# 2. Zipf-Preserving Synthetic Cipher / Global Token-Permutation Syntax Control (1,000 runs)
VERBS_RX = {"piglia","prendi","recipe","bolli","bollire","bolla","mescola","mischia","pesta","pestare","trita","poni","metti","mettono","dà","dare","bevi","bere","ungi","ungere","lava","lavare","leva","toglie","sana","giova","cuocilo","getta","gettali","consumi","disfaccia","fondili","sondili","fa","fanne"}
INGREDIENTS = {"acqua","aceto","olio","vino","mele","miele","sale","pepe","cera","latte","sangue","sugo","succo","sughi","polvere","erba","erbe","herba","herbe","radice","radici","foglie","fiore","fiori","seme","semi","scorza","rosa","rose","rosato","rosata","violato","ruta","salvia","menta","assenzio","finocchio","zafferano","cotogni","eupatorio","nardo","spica","ireos","agarico","aloè","mirra","incenso","mastice","iusquiamo","zucchero","zuccaro","uovo","d'uovo","grasso","colombo","salcio","borace","bore"}
MEASURES = {"dramma","dramme","oncia","once","libra","libre","parte","parti","poco","molto","tanto","mezzo","ana","uno","una","due","tre","quattro","cinque","sei","sette","otto","nove","dieci","primo","prima","secondo","seconda","terzo","terza"}
ANATOMY = {"capo","testa","occhi","occhio","orecchie","naso","bocca","denti","lingua","gola","collo","petto","cuore","stomaco","ventre","fegato","milza","reni","vescica","matrice","culo","giunture","nervi","ossa","carne","pelle","piaga","piaghe","aposteme","durezza","dolore","doglia","duole","febbre","tosse","catarro","morici","vermi","veleno","infermità","male"}

def pos_tag(w):
    if w in VERBS_RX: return "VERB"
    if w in INGREDIENTS: return "INGR"
    if w in MEASURES: return "MEAS"
    if w in ANATOMY: return "ANAT"
    return "FUNC"

canon = {("VERB","INGR"), ("INGR","MEAS"), ("MEAS","INGR"), ("VERB","ANAT"), ("INGR","VERB")}
obs_bi = 0
for l in para_lines:
    seq = [pos_tag(l1_it[t]) for t in l if t in l1_it]
    obs_bi += sum(1 for a, b in zip(seq, seq[1:]) if (a, b) in canon)

# Global stream permutation preserves exact Zipf frequencies & exact line lengths
flat_stream = [t for l in para_lines for t in l]
line_lens = [len(l) for l in para_lines]
cipher_null_bi = []
for _ in range(1000):
    perm_stream = rng.permutation(flat_stream)
    idx = 0
    c_bi = 0
    for ln in line_lens:
        seg = perm_stream[idx:idx+ln]
        idx += ln
        seq = [pos_tag(l1_it[t]) for t in seg if t in l1_it]
        c_bi += sum(1 for a, b in zip(seq, seq[1:]) if (a, b) in canon)
    cipher_null_bi.append(c_bi)

cipher_null_bi = np.array(cipher_null_bi)
z_ciph = (obs_bi - cipher_null_bi.mean()) / (cipher_null_bi.std() + 1e-9)
p_ciph = (np.sum(cipher_null_bi >= obs_bi) + 1) / 1001

print("=== Reviewer-Proof Null Control Results (1,000 Permutations Each) ===")
print(f"1. Frequency-Matched Out-of-Sample H+P Transfer:")
print(f"   Observed rho = {obs_rho:+.4f} vs. Freq-Matched Null = {freq_null_rhos.mean():+.4f} +/- {freq_null_rhos.std():.4f} | z = {z_freq:+.2f} SD, p = {p_freq:.4f}")
print(f"2. Zipf-Preserving Synthetic Cipher / Stream-Shuffle Syntax Control:")
print(f"   Observed Canon Bigrams = {obs_bi} vs. Synthetic Null = {cipher_null_bi.mean():.1f} +/- {cipher_null_bi.std():.1f} | z = {z_ciph:+.2f} SD, p = {p_ciph:.4f}")
