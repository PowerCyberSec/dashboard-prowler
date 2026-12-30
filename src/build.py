# Lê o repositório oficial prowler-cloud/prowler (tag 5.55.0) e gera os quatro arquivos do painel.
# Uso: python3 src/build.py CAMINHO_DO_REPOSITORIO_PROWLER dados
# Nada é calculado além de contagens. Os textos em português são tradução própria, resumida e não oficial.
import json, glob, os, sys
R = sys.argv[1]; OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
TAG = "5.55.0"; COMMIT = "1fe7b9bfb5836b03cb3ad7a2b9f8b00f425a5c9b"
PROVS = ("aws", "azure")
def save(name, rows):
    with open(f"{OUT}/{name}.json", "w", encoding="utf-8") as f:
        json.dump({"rows": rows}, f, ensure_ascii=False, separators=(",", ":"))
    print(name, len(rows), os.path.getsize(f"{OUT}/{name}.json"))
AQUI = os.path.dirname(os.path.abspath(__file__)) + "/traducoes"
PT = json.load(open(AQUI + "/titulos.json", encoding="utf-8"))
PAD = json.load(open(AQUI + "/padroes.json", encoding="utf-8"))  # nome e explicação em português, texto próprio

# O que esta versão pública mostra de cada requisito.
# completo: obras do governo dos EUA, em domínio público nos EUA.
COMPLETO = ("NIST-", "FedRAMP", "FedRamp", "CISA", "HIPAA", "GxP-21-CFR", "CMMC", "FFIEC")
# codigo: entidades que restringem a reprodução. Os demais mostram o título, se houver um campo próprio para ele.
CODIGO = {"CIS": "https://www.cisecurity.org/cis-benchmarks", "CIS-Controls": "https://www.cisecurity.org/controls", "PCI": "https://www.pcisecuritystandards.org/",
          "ISO27001": "https://www.iso.org/standard/27001", "SOC2": "https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022", "CSA-CCM": "https://cloudsecurityalliance.org/research/cloud-controls-matrix"}
def modo(fw, rows):
    if fw.startswith(COMPLETO): return "completo"
    return "titulo" if fw not in CODIGO and any(r[1] for r in rows) else "codigo"
TX = {}  # id: [o que é verificado, risco, o que fazer], tradução própria resumida
for f in sorted(glob.glob(AQUI + "/verificacoes/*.txt")):
    for bloco in open(f, encoding="utf-8").read().split("\n#")[0:]:
        l = bloco.lstrip("#").strip().split("\n")
        if len(l) == 4: TX[l[0].strip()] = l[1:]
checks, ids = [], {}
for p in PROVS:
    ids[p] = set()
    for f in sorted(glob.glob(f"{R}/prowler/providers/{p}/services/**/*.metadata.json", recursive=True)):
        m = json.load(open(f, encoding="utf-8"))
        assert m["CheckID"] not in ids[p]; ids[p].add(m["CheckID"])
        rem = m["Remediation"]
        checks.append(dict(id=m["CheckID"], titulo=m["CheckTitle"], titulo_pt=PT[m["CheckID"]], provedor=p, servico=m["ServiceName"],
            severidade=m["Severity"], categorias=" ".join(m["Categories"]), recurso=m["ResourceType"],
            descricao=m["Description"], risco=m["Risk"], recomendacao=rem["Recommendation"]["Text"],
            cli=rem["Code"]["CLI"], link=rem["Recommendation"]["Url"], frameworks="", **dict(zip(("verifica_pt", "risco_pt", "fazer_pt"), TX.get(m["CheckID"], ("", "", ""))))))
fws, reqs, score, used = [], {p: [] for p in PROVS}, [], {}
def framework(p, key, fw, ver, name, rows, pasta=""):
    assert all(c in ids[p] for r in rows for c in r[3]), key
    if not any(r[3] for r in rows): return
    cs = set(c for r in rows for c in r[3])
    for c in cs: used.setdefault((p, c), []).append(key)
    fws.append(dict(chave=f"{p}/{key}", id=key, provedor=p, framework=fw, versao=ver, nome=name, nome_pt=PAD[fw][0], explicacao=PAD[fw][1], texto=modo(fw, rows), oficial=CODIGO.get(fw, ""),
        fonte=f"https://github.com/prowler-cloud/prowler/blob/{TAG}/prowler/compliance/{pasta}{key}.json", requisitos=len(rows),
        com_check=sum(bool(r[3]) for r in rows), sem_check=sum(not r[3] for r in rows), checks=len(cs)))
    m = modo(fw, rows)
    for n, (i, nm, d, c) in enumerate(rows):
        reqs[p].append(dict(chave=f"{key}/{n}", framework=key, id=i, nome=nm if m != "codigo" and nm != d else "", descricao=d if m == "completo" else "", checks=" ".join(c)))
for p in PROVS:
    for f in sorted(glob.glob(f"{R}/prowler/compliance/{p}/*.json")):
        d = json.load(open(f, encoding="utf-8")); key = os.path.basename(f)[:-5]
        framework(p, key, d["Framework"], d.get("Version", ""), d["Name"],
            [(r["Id"], r.get("Name") or (r["Attributes"][0]["Title"] if d["Framework"] == "ProwlerThreatScore" else ""), r["Description"], r["Checks"]) for r in d["Requirements"]], p + "/")
        if key.startswith("prowler_threatscore"):
            for r in d["Requirements"]:
                a, = r["Attributes"]
                score.append(dict(chave=f"{p}/{r['Id']}", provedor=p, id=r["Id"], titulo=a["Title"], pilar=a["Section"], subpilar=a["SubSection"], risco=a["LevelOfRisk"], peso=a["Weight"]))
for f in sorted(glob.glob(f"{R}/prowler/compliance/*.json")):
    d = json.load(open(f, encoding="utf-8"))
    for p in PROVS:
        framework(p, os.path.basename(f)[:-5], d["framework"], d.get("version", ""), d["name"],
            [(r["id"], r.get("name") or "", r["description"], r["checks"].get(p, [])) for r in d["requirements"]])
for c in checks: c["frameworks"] = " ".join(used.get((c["provedor"], c["id"]), []))
assert len({c["id"] for c in checks}) == len(checks)
save("checks", checks); save("frameworks", fws); save("threatscore", score)
for p in PROVS: save(f"requisitos_{p}", reqs[p])
