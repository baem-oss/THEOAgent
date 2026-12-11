#!/usr/bin/env python3
"""One-off local DEV update via native OpenWebUI API; no RAG/DB mutations."""
import copy
import getpass
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

REF = "e078a12133b990b1d9569a785db31b81e64ef300"
OLD_PIPE = "c433252dc2e671d33018a024ccc5d5a8cadd563885bc568ed191f76f42534441"
OLD_PROMPT = "fea44d99dfee4800324309f20f679cadfd984050de9347e56b3dac3e851fce29"
PROFILES = {
    "theoagent--local-dev": ("theoagent_sourceguard_v2_core_dev_clonegpt", "google/gemma-4-31b-it"),
    "theoagent-gemma-thinking": ("theoagent_sourceguard_v2_core_dev_clonegpt_clone", "@preset/theo-agent-gemma-thinking"),
}
SKILLS = {
    "cic-rechercheindex": "cic-rechercheindex",
    "exegese-homiletischer-arbeitsgang": "exegetisch-homiletischer-arbeitsgang",
    "hermeneutik": "hermeneutik",
    "homiletik": "homiletik",
    "liturgische-texte": "liturgische-texte",
    "pastorale-sensibilitaet": "pastorale-sensibilitat",
    "qualitaetskontrolle": "fachliche-qualitatskontrolle",
    "theologische-grundlagen": "theologische-grundlagen",
    "theologische-quellenpruefung": "theologische-quellenprufung",
}
BUDGET = dict(INPUT_BYTES=500000, MAX_RESULT_CHARS=200000,
              MAX_OUTPUT_TOKENS=4096, FINAL_WITH_SCHEMAS=False)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def read_source(repo, path):
    return subprocess.check_output(
        ["git", "-C", str(repo), "show", f"{REF}:Installation/{path}"]
    ).decode("utf-8")


def split_skill(raw, canonical):
    parts = raw.split("---", 2)
    require(len(parts) == 3 and not parts[0].strip(), f"Frontmatter fehlt: {canonical}")
    fields = dict(line.split(":", 1) for line in parts[1].strip().splitlines())
    require(fields["name"].strip() == canonical, f"Skill-ID falsch: {canonical}")
    desc = fields["description"].strip()
    if desc.startswith('"'):
        desc = json.loads(desc)
    return desc, parts[2].lstrip("\r\n")


def main():
    require(len(sys.argv) == 2, "Aufruf: python3 update_retrieval_test_profiles.py REPO")
    repo = Path(sys.argv[1]).resolve()
    core = read_source(repo, "sourceguard_v2_core.py")
    prompt = read_source(repo, "SYSTEMPROMPT_v0.5.3.md")
    require("version: 0.4.7" in core[:1000], "Unerwartete Core-Version")
    require("0.5.3" in prompt.splitlines()[0], "Unerwartete Prompt-Version")
    compile(core, "sourceguard_v2_core.py", "exec")
    sources = {}
    for canonical, sid in SKILLS.items():
        raw = read_source(repo, f"skills/{canonical}/SKILL.md")
        desc, body = split_skill(raw, canonical)
        sources[sid] = (raw, desc, body)

    email = input("OpenWebUI-Admin E-Mail: ").strip()
    password = getpass.getpass("OpenWebUI-Admin Passwort (nur lokal, verborgen): ")
    require(bool(email and password), "Anmeldedaten fehlen")
    req = urllib.request.Request(
        "http://127.0.0.1:5000/api/v1/auths/signin",
        data=json.dumps({"email": email, "password": password}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            session = json.load(resp)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"OpenWebUI-Anmeldung fehlgeschlagen: HTTP {e.code}") from None
    finally:
        del password, req
    require(session.get("role") == "admin", "Administratorkonto erforderlich")
    token = session.get("token")
    require(bool(token), "Anmeldung ohne Sessiontoken")
    del session
    print("ADMIN-ANMELDUNG PASS")

    def api(path, payload=None, missing_ok=False):
        url = "http://127.0.0.1:5000/api/v1/" + path
        req = urllib.request.Request(
            url, data=None if payload is None else json.dumps(payload).encode(),
            headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"},
            method="GET" if payload is None else "POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code == 404 and missing_ok:
                return None
            raise RuntimeError(f"HTTP {e.code}: {path}") from None

    def model_path(mid):
        return "models/model?id=" + urllib.parse.quote(mid)

    backup = dict(source_commit=REF, models={}, functions={}, valves={}, skills={})
    expected_skills = set(SKILLS.values()) - {"hermeneutik"}
    for mid, (fid, target) in PROFILES.items():
        model = api(model_path(mid))
        func = api(f"functions/id/{fid}")
        valves = api(f"functions/id/{fid}/valves")
        require(model["base_model_id"] == fid and model["is_active"], f"Profilabweichung: {mid}")
        require(sha(model["params"]["system"]) == OLD_PROMPT, f"Promptabweichung: {mid}")
        require(set(model["meta"]["skillIds"]) == expected_skills, f"Skillzuordnung abweichend: {mid}")
        require(func["is_active"] and sha(func["content"]) == OLD_PIPE, f"Pipeabweichung: {fid}")
        require(valves["TARGET_MODEL_ID"] == target, f"Zielmodellabweichung: {fid}")
        require(all(valves.get(k) is True for k in ("ENABLE_NATIVE_TOOLS", "ENABLE_WEB_TOOLS", "SHOW_DIAGNOSTICS")), f"Valve-Abweichung: {fid}")
        backup["models"][mid], backup["functions"][fid], backup["valves"][fid] = model, func, valves

    changes = {}
    for sid, (raw, desc, body) in sources.items():
        old = api(f"skills/id/{sid}", missing_ok=(sid == "hermeneutik"))
        backup["skills"][sid] = old
        if old is None:
            changes[sid] = dict(id=sid, name="THEOAgent - Hermeneutik und Menschenbild",
                                description=desc, content=body, meta={}, is_active=True,
                                access_grants=[])
        else:
            require(old["is_active"], f"Skill nicht aktiv: {sid}")
            # Preserve the existing storage convention and local identity.
            content = raw if old["content"].lstrip().startswith("---") else body
            if old["content"].strip() != content.strip() or old.get("description") != desc:
                new = {k: old[k] for k in ("id", "name", "meta", "is_active", "access_grants")}
                new.update(content=content, description=desc)
                changes[sid] = new

    print("SOURCE:", REF)
    print("CORE SHA256:", sha(core))
    print("PROMPT SHA256:", sha(prompt))
    print("Skill-Updates:", ", ".join(changes) or "keine")
    for model in api("models/all"):
        if model["id"] not in PROFILES:
            shared = set((model.get("meta") or {}).get("skillIds") or []) & set(changes)
            if shared:
                print("MITBETROFFEN (gemeinsame Skills):", model["name"], sorted(shared))
    print("Zielmodelle bleiben unverändert; Retrieval, Bibliothek und Index unverändert.")
    print("Valves gemäß Installationsanleitung:", BUDGET)
    if input("Update anwenden? Eingabe UPDATE: ") != "UPDATE":
        print("Abbruch ohne Schreiboperation.")
        return

    os.umask(0o077)
    from datetime import datetime
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = repo.parent / f"profile-backup-{stamp}.json"
    with dest.open("x", encoding="utf-8") as f:
        json.dump(backup, f, ensure_ascii=False, indent=2)
    print("Lokales Backup (vertraulich):", dest)

    for sid, new in changes.items():
        path = "skills/create" if backup["skills"][sid] is None else f"skills/id/{sid}/update"
        require(api(path, new), f"Skill-Update fehlgeschlagen: {sid}")
        actual = api(f"skills/id/{sid}")
        require(actual["content"].strip() == new["content"].strip() and actual["is_active"],
                f"Skill-Verifikation fehlgeschlagen: {sid}")
        print("SKILL PASS:", sid)

    for mid, (fid, target) in PROFILES.items():
        old = backup["functions"][fid]
        data = {k: old[k] for k in ("id", "name", "meta")}
        data["content"] = core
        require(api(f"functions/id/{fid}/update", data), f"Pipe-Update fehlgeschlagen: {fid}")
        valves = dict(backup["valves"][fid])
        valves.pop("SYNTHETIC_DEV_ENABLED", None)
        valves.update(BUDGET)
        api(f"functions/id/{fid}/valves/update", valves)
        actual = api(f"functions/id/{fid}")
        require(actual["is_active"] and sha(actual["content"]) == sha(core), f"Core-Verifikation fehlgeschlagen: {fid}")
        require(api(f"functions/id/{fid}/valves") == valves, f"Valve-Verifikation fehlgeschlagen: {fid}")

        old = backup["models"][mid]
        model = copy.deepcopy({k: old[k] for k in
                               ("id", "name", "base_model_id", "params", "meta", "is_active", "access_grants")})
        model["params"]["system"] = prompt
        model["meta"]["skillIds"].append("hermeneutik")
        require(api("models/model/update", model), f"Profil-Update fehlgeschlagen: {mid}")
        actual = api(model_path(mid))
        for key in ("base_model_id", "is_active", "params", "meta"):
            require(actual[key] == model[key], f"Profil-Verifikation abweichend: {mid}/{key}")
        print("PROFIL PASS:", mid, "Core 0.4.7 | Prompt 0.5.3 | 9 Skills |", target)

    print("UPDATE PASS – native API-Verifikation abgeschlossen; Chat-Live-Test noch offen.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("STOP:", exc, file=sys.stderr)
        print("Falls bereits Schreiboperationen erfolgt sind: Backup behalten, nicht blind erneut ausführen.", file=sys.stderr)
        sys.exit(1)
