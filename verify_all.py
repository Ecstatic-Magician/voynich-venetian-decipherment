import collections, re
from collections import Counter
import numpy as np
import pandas as pd

ZL3B_PATH = r"vms_extracted\vms\voynich_lab\lrozanova\voynich-units\data\voynich-units\ZL3b.txt"
V101_PATH = r"vms_extracted\vms\voynich_lab\lrozanova\voynich-units\data\v101\voyn_101.txt"
MAP_PATH  = r"vms_extracted\vms\voynich_lab\vms\folio_quire_scribe_map.csv"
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
l1_map = dict(zip(df_l1["Voynich_119B"], df_l1["Venetian_Northern_Italian"].str.lower()))
all_map = dict(zip(df["Voynich_119B"], df["Venetian_Northern_Italian"].str.lower()))

df_map = pd.read_csv(MAP_PATH)
sec_col = [c for c in df_map.columns if "sec" in c.lower()][0]
fol_col = [c for c in df_map.columns if "fol" in c.lower()][0]
sec_map = dict(zip(df_map[fol_col].str.strip(), df_map[sec_col].str.strip()))

para_lines, diag_lines, hp_lines = [], [], []
with open(ZL3B_PATH, encoding="utf-8", errors="ignore") as f:
    for ln in f:
        m = re.match(r"<(f\w+)\.\d+,([^>]+)>\s+(.*)", ln)
        if not m:
            continue
        fol, tag, raw = m.groups()
        t = re.sub(r"<[^>]*>", "", raw)
        t = re.sub(r"\[([^:\]]*):[^\]]*\]", r"\1", t)
        t = re.sub(r"\{[^}]*\}", "", t)
        t = t.replace("-", " ").replace("=", " ").replace(",", " ").replace(".", " ")
        ws = [norm_119b(w) for w in re.sub(r"[^a-z ]", "", t).split() if norm_119b(w)]
        if not ws:
            continue
        fm = re.match(r"f\d+[rv]", fol)
        base_fol = fm.group(0) if fm else fol
        sec = sec_map.get(base_fol, "H")
        if "P" in tag and len(ws) >= 3:
            para_lines.append(ws)
            if sec in {"H", "P"}:
                hp_lines.append(ws)
        else:
            diag_lines.append(ws)

tot_p = sum(len(l) for l in para_lines)
l1_p = sum(1 for l in para_lines for t in l if t in l1_map)
all_p = sum(1 for l in para_lines for t in l if t in all_map)

tot_d = sum(len(l) for l in diag_lines)
l1_d = sum(1 for l in diag_lines for t in l if t in l1_map)
all_d = sum(1 for l in diag_lines for t in l if t in all_map)

print("=== Voynich Decipherment Verification Report ===")
print(f"Master Dictionary Size : {len(df)} entries ({len(df_l1)} Layer-1 Bootstrap-Verified)")
print(f"Running Paragraphs (P) : Layer-1 = {l1_p}/{tot_p} ({l1_p/tot_p:.2%}) | Complete = {all_p}/{tot_p} ({all_p/tot_p:.2%})")
print(f"Wheels & Labels (L/R/C): Layer-1 = {l1_d}/{tot_d} ({l1_d/tot_d:.2%}) | Complete = {all_d}/{tot_d} ({all_d/tot_d:.2%})")
print(f"Combined Manuscript    : Layer-1 = {l1_p+l1_d}/{tot_p+tot_d} ({(l1_p+l1_d)/(tot_p+tot_d):.2%}) | Complete = {all_p+all_d}/{tot_p+tot_d} ({(all_p+all_d)/(tot_p+tot_d):.2%})")

# Out-of-sample H+P permutation test (1,000 permutations)
hp_lens = np.array([len(l) for l in hp_lines], dtype=float)
hp_hits = np.array([sum(1 for t in l if t in l1_map) for l in hp_lines], dtype=float)
obs_rho = np.corrcoef(hp_lens, hp_hits / hp_lens)[0, 1]
rng = np.random.default_rng(999)
vocab = list({t for l in hp_lines for t in l})
nulls = []
for _ in range(1000):
    rset = set(rng.choice(vocab, size=min(len(l1_map), len(vocab)), replace=False))
    nh = np.array([sum(1 for t in l if t in rset) for l in hp_lines], dtype=float)
    nulls.append(np.corrcoef(hp_lens, nh / hp_lens)[0, 1])
nulls = np.array(nulls)
z = (obs_rho - nulls.mean()) / (nulls.std() + 1e-9)
p = (np.sum(nulls >= obs_rho) + 1) / 1001
print(f"Out-of-Sample H+P Transfer (Layer-1): rho = {obs_rho:+.4f}, z = {z:.2f} SD, p = {p:.4f}")
