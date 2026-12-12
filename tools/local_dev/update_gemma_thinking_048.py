#!/usr/bin/env python3
"""Install the tested 0.4.8 candidate in the local Gemma Thinking pipe only."""
import getpass
import hashlib
import json
import os
from datetime import datetime
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

REF = "2ec83a0b337479e8053d6a0919a8eddf4a93a72d"
CORE_BLOB = "53a7c75961c5443159119db87c2ee478e15108e7"
CORE_PATH = "tools/local_dev/sourceguard_v2_core.py"
OLD_CORE_SHA = "4cc04cc23f54d71c36b5a8caeac00c4570c94642fb161bbe7830187f95f5fd31"
PROMPT_SHA = "410e48a5f4065a8855e9a9b61be5a92856fcf113c3f8354cc3a11aa129df6d23"
MID = "theoagent-gemma-thinking"
FID = "theoagent_sourceguard_v2_core_dev_clonegpt_clone"
TARGET = "@preset/theo-agent-gemma-thinking"
LOCAL_MID = "theoagent--local-dev"
LOCAL_FID = "theoagent_sourceguard_v2_core_dev_clonegpt"
SKILLS = {
    "cic-rechercheindex", "exegetisch-homiletischer-arbeitsgang",
    "hermeneutik", "homiletik", "liturgische-texte", "pastorale-sensibilitat",
    "fachliche-qualitatskontrolle", "theologische-grundlagen",
    "theologische-quellenprufung",
}
BASE_URL = "http://127.0.0.1:5000/api/v1/"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def request(path, payload=None, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(
        BASE_URL + path,
        data=None if payload is None else json.dumps(payload).encode(),
        headers=headers,
        method="GET" if payload is None else "POST",
    )
    try:
        # Never forward credentials or authorization to another host on redirect.
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *args, **kwargs):
                return None

        with urllib.request.build_opener(
            urllib.request.ProxyHandler({}), NoRedirect()
        ).open(req, timeout=120) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {path}") from None


def model_path(mid):
    return "models/model?id=" + urllib.parse.quote(mid, safe="")


def main():
    require(len(sys.argv) == 2, "Aufruf: python3 update_gemma_thinking_048.py REPO")
    repo = Path(sys.argv[1]).resolve()
    spec = f"{REF}:{CORE_PATH}"
    require(git(repo, "rev-parse", spec).decode().strip() == CORE_BLOB,
            "Unerwarteter Core-Blob")
    core = git(repo, "show", spec).decode("utf-8")
    require("version: 0.4.8" in core[:1000], "Unerwartete Core-Version")
    compile(core, CORE_PATH, "exec")
    print("SOURCE PASS:", REF, "| Core SHA256:", sha(core))

    email = input("OpenWebUI-Admin E-Mail: ").strip()
    password = getpass.getpass("OpenWebUI-Admin Passwort (nur lokal, verborgen): ")
    require(bool(email and password), "Anmeldedaten fehlen")
    try:
        session = request("auths/signin", {"email": email, "password": password})
    finally:
        del password
    require(session.get("role") == "admin", "Administratorkonto erforderlich")
    token = session.get("token")
    require(bool(token), "Anmeldung ohne Sessiontoken")
    del session
    print("ADMIN-ANMELDUNG PASS")

    def api(path, payload=None):
        return request(path, payload, token=token)

    model = api(model_path(MID))
    function = api(f"functions/id/{FID}")
    valves = api(f"functions/id/{FID}/valves")
    local_model = api(model_path(LOCAL_MID))
    local_function = api(f"functions/id/{LOCAL_FID}")
    local_valves = api(f"functions/id/{LOCAL_FID}/valves")
    require(model["base_model_id"] == FID and model["is_active"],
            "Gemma-Thinking-Profil abweichend")
    require(local_model["base_model_id"] == LOCAL_FID,
            "Local-DEV-Profil abweichend")
    require(function["is_active"] and sha(function["content"]) == OLD_CORE_SHA,
            "Gemma-Thinking-Pipe ist nicht der erwartete 0.4.7-Stand")
    require(sha(model["params"]["system"]) == PROMPT_SHA,
            "Systemprompt abweichend")
    require(set(model["meta"]["skillIds"]) == SKILLS, "Skill-Zuordnung abweichend")
    require(valves["TARGET_MODEL_ID"] == TARGET, "Zielmodell abweichend")
    require(all(valves.get(k) is True for k in (
        "ENABLE_NATIVE_TOOLS", "ENABLE_WEB_TOOLS", "SHOW_DIAGNOSTICS")),
        "Werkzeug-/Diagnosekonfiguration abweichend")
    require(valves.get("INPUT_BYTES") == 500000
            and valves.get("MAX_RESULT_CHARS") == 200000
            and valves.get("MAX_OUTPUT_TOKENS") == 4096
            and valves.get("FINAL_WITH_SCHEMAS") is False,
            "Ressourcen-/Abschlusskonfiguration abweichend")
    require("ENABLE_COMPLETION_REVIEW" not in valves,
            "Abschlusskontrolle unerwartet bereits vorhanden")
    others = [m["id"] for m in api("models/all")
              if m["id"] != MID and m.get("base_model_id") == FID]
    require(not others, "Pipe wird von weiteren Modellprofilen verwendet: " + ", ".join(others))
    print("PREFLIGHT PASS: Gemma Thinking 0.4.7 | Prompt 0.5.3 | 9 Skills")
    print("Nur Pipe", FID, "und deren Valves werden aktualisiert.")

    os.umask(0o077)
    dest = repo.parent / ("gemma-thinking-047-backup-" +
                          datetime.now().strftime("%Y%m%d-%H%M%S") + ".json")
    with dest.open("x", encoding="utf-8") as handle:
        json.dump({"model": model, "function": function, "valves": valves,
                   "source_commit": REF}, handle, ensure_ascii=False, indent=2)
        handle.flush()
        os.fsync(handle.fileno())
    print("Lokales Backup (vertraulich):", dest)

    # Reuse the previously verified native API update path, without updating model or skills.
    data = {k: function[k] for k in ("id", "name", "meta")}
    data["content"] = core
    require(api(f"functions/id/{FID}/update", data), "Pipe-Update fehlgeschlagen")
    expected = dict(valves, ENABLE_COMPLETION_REVIEW=True)
    api(f"functions/id/{FID}/valves/update", expected)

    actual = api(f"functions/id/{FID}")
    require(actual["is_active"] and actual["content"] == core,
            "Core-Verifikation fehlgeschlagen")
    require(api(f"functions/id/{FID}/valves") == expected,
            "Valve-Verifikation fehlgeschlagen")
    actual_model = api(model_path(MID))
    for k in ("base_model_id", "params", "meta", "is_active", "access_grants"):
        require(actual_model[k] == model[k], f"Profilabweichung: {k}")
    require(api(model_path(LOCAL_MID)) == local_model,
            "Local-DEV-Modellprofil verändert")
    require(api(f"functions/id/{LOCAL_FID}") == local_function,
            "Local-DEV-Pipe verändert")
    require(api(f"functions/id/{LOCAL_FID}/valves") == local_valves,
            "Local-DEV-Valves verändert")
    print("CORE PASS: 0.4.8 | SHA256:", sha(actual["content"]))
    print("VALVES PASS: ENABLE_COMPLETION_REVIEW=True; alle anderen Werte unverändert")
    print("PROFIL PASS: Zielmodell, Prompt, Skills, Knowledge-Zuordnung unverändert")
    print("LOCAL DEV PASS: anderes Profil unverändert")
    print("UPDATE PASS – native API-Verifikation abgeschlossen; Chat-Live-Test noch offen.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("STOP:", exc, file=sys.stderr)
        print("Nicht blind wiederholen. Falls bereits geschrieben: lokales Backup behalten.",
              file=sys.stderr)
        sys.exit(1)
