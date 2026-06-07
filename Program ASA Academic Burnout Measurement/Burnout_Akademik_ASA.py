
"""
======================================================================
Nama  : Muhammad Lutfi Febriansyah
NIM   : 24060124140197
Kelas : Analisis dan Strategi Algoritma D

Algoritma:
1. Rule-Based System
2. Greedy Heuristic
3. BFS
4. DFS
5. Dynamic Programming

Output:
- Tabel per mahasiswa
- Skor setiap variabel
- Prediksi vs Aktual
- Akurasi
- Ranking algoritma
======================================================================
"""
from collections import deque
from time import perf_counter

CLASSES = ["Rendah","Sedang","Tinggi","Burnout"]

DATASET = [
("Andi",5,3,20,1,8,4,3,3,"Rendah"),
("Budi",6,4,24,2,7,3,4,2,"Rendah"),
("Citra",4,2,18,1,8,5,2,4,"Rendah"),
("Dewi",5,4,22,2,7,4,3,3,"Rendah"),
("Eka",6,5,25,2,7,3,5,2,"Rendah"),
("Fajar",7,6,32,3,6,2,6,2,"Sedang"),
("Galih",8,6,35,3,6,2,7,2,"Sedang"),
("Hana",7,7,34,3,6,1,8,1,"Sedang"),
("Ivan",8,5,33,2,6,2,7,2,"Sedang"),
("Julia",7,6,31,3,6,3,6,2,"Sedang"),
("Kevin",9,8,42,4,5,1,10,1,"Tinggi"),
("Layla",9,9,45,4,5,1,12,1,"Tinggi"),
("Maya",10,8,43,4,5,0,10,1,"Tinggi"),
("Nabil",9,10,44,4,5,1,11,1,"Tinggi"),
("Olivia",10,9,46,4,4,1,12,1,"Tinggi"),
("Putra",11,12,55,5,4,0,16,0,"Burnout"),
("Qori",12,11,58,5,3,0,18,0,"Burnout"),
("Rafi",11,13,60,5,3,0,20,0,"Burnout"),
("Sari",12,12,57,5,4,0,17,0,"Burnout"),
("Toni",11,14,59,5,3,0,19,0,"Burnout"),
]

WEIGHTS = {
    "belajar":0.10,
    "tugas":0.18,
    "beban":0.20,
    "prok":0.15,
    "tidur":0.17,
    "olahraga":0.05,
    "eksternal":0.08,
    "rekreasi":0.07
}

def normalize(row):
    _,b,t,be,p,td,o,e,r,_ = row
    return {
        "belajar": b/16,
        "tugas": t/15,
        "beban": be/60,
        "prok": p/5,
        "tidur": (12-td)/12,
        "olahraga": (7-o)/7,
        "eksternal": e/20,
        "rekreasi": max(0,(4-r)/4)
    }

def score_to_class(score):
    if score < 0.30: return "Rendah"
    if score < 0.55: return "Sedang"
    if score < 0.75: return "Tinggi"
    return "Burnout"

def accuracy(actual,pred):
    return sum(a==p for a,p in zip(actual,pred))/len(actual)

# ================= RBS =================
def rbs_detail(row):
    _,b,t,be,p,td,o,e,r,_ = row
    score=0
    if td <= 4: score += 25
    if t >= 10: score += 25
    if be >= 50: score += 25
    if p >= 4: score += 25

    if score >= 75: pred="Burnout"
    elif score >= 50: pred="Tinggi"
    elif score >= 25: pred="Sedang"
    else: pred="Rendah"

    return pred, score

# ================= GREEDY =================
def greedy_detail(row):
    n=normalize(row)
    contrib={k:n[k]*v for k,v in WEIGHTS.items()}
    score=sum(contrib.values())
    return score_to_class(score), score, contrib

# ================= BFS =================
def build_state(row):
    _,_,t,b,p,td,_,_,r,_=row
    return (
        0 if b<30 else 1 if b<45 else 2,
        0 if td>=7 else 1 if td>=5 else 2,
        0 if p<=2 else 1 if p<=3 else 2,
        0 if r>=2 else 1 if r>=1 else 2
    )

def bfs_detail(row):
    st=build_state(row)
    risk=sum(st)
    if risk<=2:return "Rendah",risk
    if risk<=4:return "Sedang",risk
    if risk<=6:return "Tinggi",risk
    return "Burnout",risk

# ================= DFS =================
def dfs_score(state,d=0):
    risk=sum(state)
    if d==3:
        return risk
    vals=[risk]
    for i in range(4):
        ns=list(state)
        ns[i]=min(2,ns[i]+1)
        vals.append(dfs_score(tuple(ns),d+1))
    return sum(vals)/len(vals)

def dfs_detail(row):
    sc=dfs_score(build_state(row))
    if sc<3:return "Rendah",sc
    if sc<5:return "Sedang",sc
    if sc<7:return "Tinggi",sc
    return "Burnout",sc

# ================= DP =================
def dp_detail(row):
    n=normalize(row)
    order=list(WEIGHTS.keys())
    dp=[0.0]
    total=sum(WEIGHTS.values())
    cur=0
    for k in order:
        cur += n[k]*WEIGHTS[k]
        dp.append(cur)
    score=cur/total
    return score_to_class(score),score,dp[1:]

def print_header(title):
    print("\n"+"="*140)
    print(title)
    print("="*140)

def run_rbs():
    print_header("RULE-BASED SYSTEM")
    print(f"{'Nama':<10}{'Belajar':>5}{'Tugas':>5}{'Beban':>6}{'Prok':>5}{'Tidur':>5}{'Olahraga':>5}{'Eksternal':>5}{'Rekreasi':>5}{'RBS':>8}{'Aktual':>12}{'Sts':>6}")
    preds=[]; actual=[]
    for r in DATASET:
        p,s=rbs_detail(r)
        preds.append(p); actual.append(r[-1])
        print(f"{r[0]:<10}{r[1]:>5}{r[2]:>5}{r[3]:>6}{r[4]:>5}{r[5]:>5}{r[6]:>5}{r[7]:>5}{r[8]:>5}{s:>8}{r[-1]:>12}{('✓' if p==r[-1] else '✗'):>6}")
    return accuracy(actual,preds)

def run_greedy():
    print_header("GREEDY HEURISTIC")
    print(f"{'Nama':<10}{'Belajar':>7}{'Tugas':>7}{'BebanAdmk':>7}{'Prok':>7}{'Tidur':>7}{'Olahraga':>7}{'Eksternal':>7}{'Rekreasi':>7}{'Score':>9}{'Pred':>12}")
    preds=[]; actual=[]
    for r in DATASET:
        p,s,c=greedy_detail(r)
        preds.append(p); actual.append(r[-1])
        print(f"{r[0]:<10}{c['belajar']:>7.2f}{c['tugas']:>7.2f}{c['beban']:>7.2f}{c['prok']:>7.2f}{c['tidur']:>7.2f}{c['olahraga']:>7.2f}{c['eksternal']:>7.2f}{c['rekreasi']:>7.2f}{s:>9.3f}{p:>12}")
    return accuracy(actual,preds)

def run_bfs():
    print_header("BFS")
    print(f"{'Nama':<10}{'State':>20}{'Risk':>10}{'Prediksi':>12}{'Aktual':>12}")
    preds=[]; actual=[]
    for r in DATASET:
        p,risk=bfs_detail(r)
        preds.append(p); actual.append(r[-1])
        print(f"{r[0]:<10}{str(build_state(r)):>20}{risk:>10}{p:>12}{r[-1]:>12}")
    return accuracy(actual,preds)

def run_dfs():
    print_header("DFS")
    print(f"{'Nama':<10}{'State':>20}{'DFS Score':>12}{'Prediksi':>12}")
    preds=[]; actual=[]
    for r in DATASET:
        p,s=dfs_detail(r)
        preds.append(p); actual.append(r[-1])
        print(f"{r[0]:<10}{str(build_state(r)):>20}{s:>12.2f}{p:>12}")
    return accuracy(actual,preds)

def run_dp():
    print_header("DYNAMIC PROGRAMMING")
    print(f"{'Nama':<10}{'DP1':>7}{'DP2':>7}{'DP3':>7}{'DP4':>7}{'DP5':>7}{'DP6':>7}{'DP7':>7}{'DP8':>7}{'Final':>8}{'Pred':>12}")
    preds=[]; actual=[]
    for r in DATASET:
        p,s,dp=dp_detail(r)
        preds.append(p); actual.append(r[-1])
        print(f"{r[0]:<10}" + "".join(f"{x:>7.2f}" for x in dp[:8]) + f"{s:>8.2f}{p:>12}")
    return accuracy(actual,preds)

if __name__=="__main__":
    print("\\nBURNOUT DETECTION SYSTEM v2.0\\n")

    acc_rbs=run_rbs()
    acc_g=run_greedy()
    acc_b=run_bfs()
    acc_d=run_dfs()
    acc_dp=run_dp()

    print_header("RANKING ALGORITMA")
    ranks=[
        ("Rule-Based",acc_rbs),
        ("Greedy",acc_g),
        ("BFS",acc_b),
        ("DFS",acc_d),
        ("Dynamic Programming",acc_dp)
    ]
    ranks.sort(key=lambda x:x[1],reverse=True)

    print(f"{'Rank':<8}{'Algoritma':<25}{'Accuracy'}")
    for i,(n,a) in enumerate(ranks,1):
        print(f"{i:<8}{n:<25}{a:.2%}")
