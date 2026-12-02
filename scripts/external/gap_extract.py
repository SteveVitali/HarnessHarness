#!/usr/bin/env python3
"""gap_extract.py — the hh-gap-extract/1 producer (R8.16; launch spec §2.3,
REQ-LA-201/205/210/212/213/215, REQ-LB-306/342; note 45 F1/F11 stage X).

A read-only act on the operator machine: per-slot derived evidence from
retained run roots, every file read only after its sha256 equals its
committed manifest-chain entry. The record holds labels and
manifest-relative names, never a retained-root path, and no transcript
text. A file without a manifest entry is never read as evidence: its
measure is ``unavailable{manifest_entry_absent}``.

  gap_extract.py --emit --root DIR   DIR holds the retained roots
  gap_extract.py --check-manifests   CI: every committed file pin against
                                     the committed manifests and chain

Exit 0 clean, 1 drift, 2 refusal.
"""
import argparse
import io
import json
import re
import statistics
import sys
import tarfile
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import extlib as X  # noqa: E402
from extlib import Refusal, records  # noqa: E402

NAME = "gap_extract"
PRODUCER = "scripts/external/gap_extract.py"
OUT = X.REPORTS + "2026-12-02-gap-extract.json"
RECORDED_AT = "2026-12-02"  # date -u at authoring (R8.16); never re-read
H = X.REPORTS + "compute/harvest/"
MAN = {"w4": H + "fp-w4/MANIFEST.sha256",
       "w4x": H + "fp-w4x/MANIFEST.sha256",
       "p4c-completion": H + "p4-p4c-completion/MANIFEST.sha256"}
UPLOAD = X.REPORTS + "archive/2026-11-28-p4-p4c-upload.json"
UPLOAD_PATH = "p4c/harvest/MANIFEST.sha256"
WINDOWS = {"w4": X.REPORTS + "2026-11-19-fp-w4-window.json",
           "w4x": X.REPORTS + "2026-11-20-fp-w4x-window.json",
           "p4c-r5c": X.REPORTS + "2026-11-28-fp-p4c-window-r5c.json"}
ARMS = {"w4": ("mini-swe-agent",), "w4x": ("pi", "claude-code"),
        "p4c-r5c": ("baseline", "V1")}
# retained layout under --root; names only, never recorded
ROOTS = {"w4": "w4/harvest/run-root-w4", "w4x": "w4x/harvest/run-root-w4x",
         "p4c": "p4c/run-root"}
# the completion harvest is committed: its run root is read from the tar
TAR = H + "p4-p4c-completion/run-root.tar.gz"
HARVEST = X.REPORTS + "compute/2026-11-28-p4-p4c-completion-harvest.json"
PROXY = {"w4": ("proxy-store", "fp-w4-main"),
         "w4x": ("proxy-store-a4", "w4x-main")}
LABEL = {"w4": "operator archive (private): W4 run root",
         "w4x": "operator archive (private): W4x run root",
         "p4c-r5c": "P4-C: first-window run root (public archive "
                    "39babad76e42) and the committed completion harvest"}
PATTERNS = [
    {"id": "net-failure/1", "flags": "i", "regex":
     r"Network is unreachable|network (still )?unreachable|no "
     r"(internet|network) access|Could not resolve host|Temporary failure "
     r"in name resolution|Failed to establish a new connection"},
    {"id": "v8-heap-oom/1", "flags": "", "regex":
     r"FATAL ERROR: [^\n]*JavaScript heap out of memory"}]
NET = re.compile(PATTERNS[0]["regex"].encode(), re.I)
OOM = re.compile(PATTERNS[1]["regex"].encode())
NO_ENTRY = "unavailable{manifest_entry_absent}"
NOTES = [
    {"at": RECORDED_AT, "text":
     "Note 45 F1 says the retained P4-C MANIFEST.sha256 lists every slot "
     "file. It lists 148 slots (the first window). The note is not edited; "
     "this is the correction."},
    {"at": RECORDED_AT, "text":
     "For 220 of the 370 r5c slots only slot-result.json has a committed "
     "manifest entry (p4-p4c-completion); their store contents have none, "
     "so their network markers are unavailable{manifest_entry_absent}. "
     "Operator ruling relayed by the coordinator, 2026-12-02; GATE "
     "DECISIONS rows pending."},
    {"at": RECORDED_AT, "text":
     "Note 45 F4 quotes the V8 heap-out-of-memory message from "
     "collect/agent-stderr.txt; in the retained files it is in "
     "collect/agent-stdout.txt (the shell's abort line is in stderr)."}]


class Manifest(object):
    """``<sha>  ./name`` lines; a file is read only against its entry."""

    def __init__(self, mid, raw):
        self.id, self.sha256 = mid, records.sha256_hex(raw)
        self.entries = {}
        for ln in raw.decode("utf-8").splitlines():
            sha, _, name = ln.partition("  ")
            self.entries[name] = sha

    def read(self, root, name):
        """Verified bytes, or refused{manifest_sha256_mismatch}; a name
        with no entry refuses too — it is never evidence."""
        want = self.entries.get(name)
        if isinstance(root, dict):
            raw = root.get(name)
        else:
            f = Path(root) / name[2:]
            raw = f.read_bytes() if f.is_file() else None
        if want is None or raw is None or records.sha256_hex(raw) != want:
            raise Refusal("refused{manifest_sha256_mismatch:%s}" % name)
        return raw

    def ref(self, role, name):
        return {"role": role, "manifest": self.id, "name": name,
                "sha256": self.entries[name]}

    def under(self, prefix):
        return sorted(n for n in self.entries if n.startswith(prefix))

    def set_ref(self, role, prefix):
        names = self.under(prefix)
        return {"role": role, "manifest": self.id, "name": prefix,
                "members": len(names), "sha256": self.set_sha(names)}

    def set_sha(self, names):
        return records.sha256_hex("".join(
            "%s  %s\n" % (self.entries[n], n) for n in names).encode())


def load_manifests(inp, root=None):
    """Committed manifests; the P4-C first-window manifest (public archive)
    is read from the retained root and must equal its committed pin."""
    out = {m: Manifest(m, inp.read(p)) for m, p in MAN.items()}
    pin = [f["sha256"] for f in inp.doc(UPLOAD)["files"]
           if f["path"] == UPLOAD_PATH][0]
    if root is not None:
        m = Manifest("p4c", (Path(root) / "p4c/MANIFEST.sha256").read_bytes())
        if m.sha256 != pin:
            raise Refusal("refused{manifest_sha256_mismatch:%s}"
                          % UPLOAD_PATH)
        out["p4c"] = m
    return out, pin


def completion_root(inp):
    """{member: bytes} of the committed completion harvest, whose sha256
    the committed harvest record pins."""
    pin = inp.doc(HARVEST)["harvest"]["run_root_tar"]["sha256"]
    with tarfile.open(fileobj=io.BytesIO(inp.read(TAR, pin))) as t:
        return {m.name: t.extractfile(m).read() for m in t if m.isfile()}


def events(raw, classes):
    """(class, payload) of a write-ahead ledger's event lines."""
    for ln in raw.splitlines():
        d = json.loads(ln.decode("utf-8"))
        v = d.get("v")
        if d.get("k") == "e" and v["class"] in classes:
            yield v["class"], v["payload"]


def med(xs):
    return round(Fraction(statistics.median([Fraction(x) for x in xs])))


def unmatched(slot):
    raise Refusal("refused{slot_unmatched:%s}" % slot)


# ── P2 (W4 mini-swe-agent; W4x Pi, Claude Code) ───────────────────────

def find_slot(man, root, sid, want):
    """The one retained directory whose slot-result equals the committed
    window's (slot_id, rc, wall_ms)."""
    hits = []
    for name in man.entries:
        if name.endswith("/slots/%s/slot-result.json" % sid) and (
                Path(root) / name[2:]).is_file():
            r = json.loads(man.read(root, name))
            if all(r.get(k) == want[k] for k in ("slot_id", "rc",
                                                 "wall_ms")):
                hits.append(name[:-len("slot-result.json")])
    if len(hits) != 1:
        unmatched(sid)
    return hits[0]


def egress(man, root, base, verify_denied):
    wal = [n for n in man.under(base + "mediator-store/runs/")
           if n.endswith("/events.wal")]
    if len(wal) != 1:
        unmatched(base)
    rows = [p for _c, p in events(man.read(root, wal[0]),
                                  ("security.egress.decided",))]
    deny = [p for p in rows if p["decision"] == "deny"]
    agent = [p for p in deny if p["host_norm"] not in verify_denied]
    hosts = {}
    for p in agent:
        hosts[p["host_norm"]] = hosts.get(p["host_norm"], 0) + 1
    return wal[0], {
        "decided_rows": len(rows), "deny_rows": len(deny),
        "agent_phase_denied_hosts": [{"host": h, "rows": hosts[h]}
                                     for h in sorted(hosts)],
        "verify_phase_denied_hosts": sorted(verify_denied),
        "phase_basis": "verify phase = the runner's cell-report "
                       "denied_hosts; every other deny row is agent phase"}


def proxy_calls(man, root, window):
    """{slot: [call]} from the window's proxy ledger and its receipts, with
    the source block that pins both."""
    store, run = PROXY[window]
    wal = "./%s/runs/%s/events.wal" % (store, run)
    out, used = {}, []
    for _c, p in events(man.read(root, wal), ("model.call.completed",)):
        name = "./%s/blobs/%s" % (store, p["response_ref"].split(":")[1])
        doc = json.loads(man.read(root, name))["proxy"]
        if doc.get("schema") != "hh.model_proxy.receipt/1":
            raise Refusal("refused{receipt_schema:%s}" % name)
        used.append(name)
        tok = doc["usage"].get("view", {}).get("tokens.output.total")
        if doc["usage"].get("source") == "absent":
            tok = None  # SSE usage absent: unmetered, never zero
        eff = doc["mutations"].get("effort") or {}
        out.setdefault(doc["slot_id"], []).append({
            "latency": p["timing"]["latency_ms"],
            "queue": p["timing"]["queue_wait_ms"],
            "tokens": tok if isinstance(tok, int) else None,
            "requested": eff.get("requested"), "applied": eff.get("applied"),
            "via": eff.get("path"), "served": p.get("served_model")})
    used = sorted(set(used))
    return out, {"wal": man.ref("mediator_wal", wal)["sha256"],
                 "wal_name": wal, "receipts": len(used),
                 "receipts_set_sha256": man.set_sha(used)}


def tally(xs):
    return [{"value": "null" if k is None else k, "calls": xs.count(k)}
            for k in sorted(set(xs), key=str)]


def call_block(calls):
    if not calls:
        return "unavailable{no_proxy_record}"
    toks = [c["tokens"] for c in calls]
    metered = all(t is not None for t in toks)
    served = {c["served"] for c in calls}
    return {
        "n": len(calls), "latency_ms_median": med([c["latency"]
                                                   for c in calls]),
        "queue_wait_ms_max": max(c["queue"] for c in calls),
        "completion_tokens_sum": sum(toks) if metered
        else "unmetered{sse_usage_absent}",
        "effort_requested": tally([c["requested"] for c in calls]),
        "effort_applied": tally([c["applied"] for c in calls]),
        "served_model": "unavailable{streaming}" if None in served
        else sorted(served)}


def p2_slots(window, win, mans, root):
    man, base_root = mans[window], Path(root) / ROOTS[window]
    calls, proxy = proxy_calls(man, base_root, window)
    out, by_arm = [], {}
    for sid in sorted(win["slot_results"]):
        r = win["slot_results"][sid]
        if r["arm"] not in ARMS[window]:
            continue
        base = find_slot(man, base_root, sid, r)
        rep = json.loads(man.read(base_root, base + "cell-report.json"))
        wal, eg = egress(man, base_root, base, rep["denied_hosts"])
        files = [man.ref("slot_result", base + "slot-result.json"),
                 man.ref("cell_report", base + "cell-report.json"),
                 man.ref("mediator_wal", wal)]
        crash = "none"
        m = re.match(r"^exited\{([1-9]\d*)\}$", rep["agent_end_cause"])
        if m:
            hit = []
            for role in ("agent_stderr", "agent_stdout"):
                name = base + "collect/%s.txt" % role.replace("_", "-")
                files.append(man.ref(role, name))
                if OOM.search(man.read(base_root, name)):
                    hit.append(role)
            crash = {"exit": int(m.group(1)), "marker_id": PATTERNS[1]["id"],
                     "marker_matched": bool(hit), "marker_in": hit}
        by_arm.setdefault(r["arm"], []).extend(calls.get(sid, []))
        out.append({
            "window": window, "slot_id": sid, "arm": r["arm"],
            "task": r["task"], "replicate": r["replicate"], "files": files,
            "agent_end_cause": rep["agent_end_cause"],
            "verify_attempts": rep["verify_attempts"], "egress": eg,
            "net_failure": "not_applicable{mediated_cell}", "crash": crash,
            "model_calls": call_block(calls.get(sid, []))})
    return out, proxy, [arm_block(window, a, by_arm[a])
                        for a in sorted(by_arm)]


def arm_block(window, arm, calls):
    toks = [c["tokens"] for c in calls]
    return dict(call_block(calls), window=window, arm=arm,
                effort_set_via=tally([c["via"] for c in calls]),
                completion_tokens_per_call_median_x2=med(
                    [2 * t for t in toks]) if None not in toks
                else "unmetered{sse_usage_absent}")


# ── P4-C r5c (370 slots) ──────────────────────────────────────────────

def p4c_slots(win, mans, root, tar):
    comp, first = mans["p4c-completion"], mans["p4c"]
    out = []
    for sid in sorted(win["slot_results"]):
        r, base = win["slot_results"][sid], "./slots/%s/" % sid
        res = base + "slot-result.json"
        doc = json.loads(comp.read(tar, res))
        if any(doc.get(k) != r[k] for k in ("slot_id", "rc", "wall_ms")):
            unmatched(sid)
        files, net = [comp.ref("slot_result", res)], NO_ENTRY
        calls = NO_ENTRY
        # the store's own pin: the completion manifest for the re-executed
        # slots, else the first-window manifest when it names the slot and
        # its slot-result is the committed one
        if comp.under(base + "store/blobs/"):
            man, sroot = comp, tar
        elif first.entries.get(res) == comp.entries[res]:
            man, sroot = first, Path(root) / ROOTS["p4c"]
        else:
            man = None
        if man is not None:
            blobs = man.under(base + "store/blobs/")
            hit = [bool(NET.search(man.read(sroot, n))) for n in blobs]
            net = {"regex_id": PATTERNS[0]["id"], "matched": any(hit)}
            files.append(man.set_ref("slot_store_set", base + "store/blobs/"))
            lat = [p["timing"]["latency_ms"] for n in man.under(
                base + "store/runs/") if n.endswith("/events.wal")
                for _c, p in events(man.read(sroot, n),
                                    ("model.call.completed",))]
            calls = {"n": len(lat), "latency_ms_median": med(lat)} if lat \
                else "unavailable{no_completed_call}"
        out.append({
            "window": "p4c-r5c", "slot_id": sid, "arm": r["arm"],
            "task": r["task"], "replicate": r["replicate"], "files": files,
            "agent_end_cause": "drive_rc{%d}" % r["rc"],
            "verify_attempts": "not_recorded",
            "egress": "not_applicable{no_mediator}", "net_failure": net,
            "crash": "unavailable{no_agent_stderr}", "model_calls": calls})
    return out


def source(window, n, pinned, mans, proxy=None):
    ids = {"p4c-r5c": ["p4c-completion", "p4c"]}.get(window, [window])
    chain = {"p4c": [UPLOAD + "#/files[path=%s]/sha256" % UPLOAD_PATH]}
    out = {
        "window": window, "retained_root_label": LABEL[window],
        "recompute": "public-archive" if window == "p4c-r5c"
        else "operator-archive", "slots": n,
        "state": "verified" if pinned == n else
        "partial{store_pinned:%d of %d; rest manifest_entry_absent}"
        % (pinned, n),
        "manifests": [{"id": i, "sha256": mans[i].sha256,
                       "committed": i in MAN,
                       "chain": chain.get(i, [MAN.get(i, "")])}
                      for i in ids]}
    if proxy:
        out["proxy"] = proxy
    return out


def build(root, inp):
    mans, _pin = load_manifests(inp, root)
    slots, sources, arms = [], [], []
    for w in ("w4", "w4x"):
        s, proxy, a = p2_slots(w, inp.doc(WINDOWS[w]), mans, root)
        slots += s
        arms += a
        sources.append(source(w, len(s), len(s), mans, proxy))
    s = p4c_slots(inp.doc(WINDOWS["p4c-r5c"]), mans, root,
                  completion_root(inp))
    slots += s
    sources.append(source("p4c-r5c", len(s), sum(
        x["net_failure"] != NO_ENTRY for x in s), mans))
    return {
        "schema": records.GAP_EXTRACT_SCHEMA, "recorded_at": RECORDED_AT,
        "ticket": "361_R8.16", "sources": sources, "arms": arms,
        "slots": slots, "patterns": PATTERNS, "dated_notes": NOTES,
        "labels": ["derived per-slot evidence; no transcript text; labels, "
                   "not paths",
                   "W4/W4x: recompute operator-archive (private archive, "
                   "Q-L57)",
                   "scope: the P2 arms of W4 (mini-swe-agent) and W4x (Pi, "
                   "Claude Code) and both arms of P4-C r5c",
                   "the net-failure pattern is a text heuristic over "
                   "model-visible blobs; it can match quoted text"],
        "refusal_vocabulary": ["refused{manifest_sha256_mismatch:<name>}",
                               "refused{slot_unmatched:<slot_id>}",
                               "unavailable{retained_input_absent:<window>}",
                               NO_ENTRY],
        "producer": records.producer_ref(X.ROOT, PRODUCER),
        "inputs": inp.refs()}


def check_manifests():
    """Offline (CI): chain pins and every file reference that a committed
    manifest can answer for."""
    rec = X.committed(OUT)
    records.check(rec, OUT)
    inp, bad, n = X.Inputs(record=rec), X.text_errors(rec), 0
    mans, pin = load_manifests(inp)
    for s in rec["sources"]:
        for m in s["manifests"]:
            want = mans[m["id"]].sha256 if m["id"] in mans else pin
            if m["sha256"] != want:
                bad.append("%s: manifest chain" % m["id"])
        px = s.get("proxy")
        if px and mans[s["window"]].entries.get(px["wal_name"]) != px["wal"]:
            bad.append("%s: proxy ledger pin" % s["window"])
    for s in rec["slots"]:
        for f in s["files"]:
            man = mans.get(f["manifest"])
            if f["manifest"] == "p4c":
                continue  # the public-archive manifest: chain-pinned only
            n += 1
            got = man.set_sha(man.under(f["name"])) if "members" in f \
                else man.entries.get(f["name"])
            if got != f["sha256"]:
                bad.append("%s: %s" % (s["slot_id"], f["name"]))
    for w, path in WINDOWS.items():
        want = {(k, r["arm"], r["task"], r["replicate"], "drive_rc{%d}" % r[
            "rc"] if w == "p4c-r5c" else "") for k, r in inp.doc(path)[
                "slot_results"].items() if r["arm"] in ARMS[w]}
        if want != {(s["slot_id"], s["arm"], s["task"], s["replicate"],
                     s["agent_end_cause"] if w == "p4c-r5c" else "")
                    for s in rec["slots"] if s["window"] == w}:
            bad.append("%s: slots are not the committed window's" % w)
    for ref in rec["inputs"]:
        inp.read(ref["path"])
    if records.producer_ref(X.ROOT, PRODUCER) != rec["producer"]:
        bad.append("producer sha256 differs from the script")
    for b in bad[:8]:
        print("%s: DRIFT — %s" % (NAME, b), file=sys.stderr)
    if not bad:
        print("%s: %d file pins equal their committed manifest entries"
              % (NAME, n))
    return 1 if bad else 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="gap_extract.py")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--emit", action="store_true")
    g.add_argument("--check-manifests", action="store_true")
    ap.add_argument("--root", metavar="DIR")
    a = ap.parse_args(argv)

    def go():
        if a.check_manifests:
            return check_manifests()
        root = Path(a.root or "")
        for w, k in (("w4", "w4"), ("w4x", "w4x"), ("p4c-r5c", "p4c")):
            if not a.root or not (root / ROOTS[k]).is_dir():
                raise Refusal("unavailable{retained_input_absent:%s}" % w)
        sha = X.emit(OUT, build(root, X.Inputs()))
        print("%s: wrote %s (sha256 %s)" % (NAME, OUT, sha))
        return 0
    return X.run(NAME, go)


if __name__ == "__main__":
    sys.exit(main())
