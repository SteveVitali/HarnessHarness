"""origins — the declared origin set (``scripts/site/config/origins.json``,
``hh-site-origins/1``; REQ-XF-009, REQ-XF-132, REQ-LB-021, REQ-LB-337).

One loader and one matcher for the renderer's public scan and the
checker's hygiene and no-third-party legs (CC1):

  dataset_origins   the REQ-XF-132 *fetch* exception (connect-src, the
                    dormant transcript viewer) — stays empty (Q-L21)
  dataset_hosts     hosts whose every mention must be declared
  reference_links   exact outbound URL prefixes (the HF board, the
                    dataset page) — anchors and text only, never a fetch
                    origin (ADR-0462; Appendix F F-04)
  site_origin       the site's own declared origin (R8.15; REQ-LB-014/
                    243; ADR-0468): canonical, og:url and og:image are
                    absolute under it, and it is the one absolute origin
                    the no-third-party leg accepts for an asset

A dataset-host mention is declared iff the URL it belongs to starts with
a declared prefix at a path boundary (``/``, ``?``, ``#`` or the end) and
its path holds no dot segment (``.``/``..``, raw or percent-encoded —
a browser would resolve it elsewhere); everything else — another path on
the host, a bare host, ``http://``, a look-alike subdomain, a dataset-host
URL hidden in front of a declared one — is undeclared.
"""
import json
import re
from pathlib import Path

from .values import Refusal

SCHEMA = "hh-site-origins/1"
REL = "scripts/site/config/origins.json"
_KEYS = ("schema", "note", "asset_origins", "dataset_origins",
         "dataset_hosts", "reference_links", "site_origin")
_SITE_ORIGIN_RE = re.compile(r"^https://[a-z0-9.-]+/(?:[A-Za-z0-9._~-]+/)*$")
_PREFIX_RE = re.compile(r"^https://([a-z0-9.-]+)(/[A-Za-z0-9._~/-]*)?$")
# a URL-ish token: a run of characters that cannot end an href or a URL
# written in text (quotes, brackets, whitespace end it)
_TOKEN_RE = re.compile(r"[^\s\"'<>()\[\]{}`\\|]+")
_TRAIL = ".,;:!"
# a path dot segment, raw or percent-encoded (%2e)
_DOTSEG_RE = re.compile(r"(?i)/(?:\.|%2e){1,2}(?=$|[/?#])")


def validate(doc):
    """Shape errors of an hh-site-origins/1 document (``[]`` when valid)."""
    if not isinstance(doc, dict):
        return ["origins: not an object"]
    errs = ["origins: missing %r" % k for k in _KEYS if k not in doc]
    errs.extend("origins: unknown member %r" % k for k in sorted(doc)
                if k not in _KEYS)
    if errs:
        return errs
    if doc["schema"] != SCHEMA:
        errs.append("origins: schema %r != %s" % (doc["schema"], SCHEMA))
    for k in ("asset_origins", "dataset_origins", "dataset_hosts",
              "reference_links"):
        if not isinstance(doc[k], list) or not all(
                isinstance(x, str) and x for x in doc[k]):
            errs.append("origins: %s is not a list of strings" % k)
    if errs:
        return errs
    if doc["dataset_origins"]:
        errs.append("origins: dataset_origins must stay empty (Q-L21; "
                    "REQ-LB-337) — a declared origin wakes the viewer")
    so = doc["site_origin"]
    if not (isinstance(so, str) and _SITE_ORIGIN_RE.match(so)):
        errs.append("origins: site_origin %r is not an https origin URL "
                    "ending in '/' (no query or fragment)" % (so,))
    elif any(h in so for h in doc["dataset_hosts"]):
        errs.append("origins: site_origin is on a dataset host")
    refs = doc["reference_links"]
    if len(set(refs)) != len(refs):
        errs.append("origins: reference_links has a duplicate prefix")
    for u in refs:
        m = _PREFIX_RE.match(u)
        if not m:
            errs.append("origins: reference link %r is not an https URL "
                        "prefix (no query, fragment or credentials)" % u)
        elif m.group(1) not in doc["dataset_hosts"]:
            errs.append("origins: reference link %r is not on a declared "
                        "dataset host" % u)
    return errs


def load(repo_root):
    """The validated origins document; a malformed one refuses (exit 2)."""
    f = Path(repo_root) / REL
    try:
        doc = json.loads(f.read_text())
    except (OSError, ValueError) as e:
        raise Refusal("origins: cannot read %s: %s" % (REL, e))
    errs = validate(doc)
    if errs:
        raise Refusal("; ".join(errs))
    return doc


def is_own(url, doc):
    """True iff ``url`` lies under the declared site origin (R8.15)."""
    so = doc.get("site_origin") or ""
    return bool(so) and url.startswith(so) and not _DOTSEG_RE.search(
        url.split("?", 1)[0].split("#", 1)[0])


def declared_prefixes(doc):
    """The prefixes a dataset-host URL may start with: the reference
    links plus any declared fetch origin (empty while dormant)."""
    return (*doc.get("reference_links", ()),
            *doc.get("dataset_origins", ()))


def is_declared(url, prefixes):
    """True iff ``url`` starts with a declared prefix at a boundary and
    carries no dot segment."""
    if _DOTSEG_RE.search(url.split("?", 1)[0].split("#", 1)[0]):
        return False
    for p in prefixes:
        if url == p or (url.startswith(p) and (
                p.endswith("/") or url[len(p)] in "/?#")):
            return True
    return False


def _normalize(tok):
    """A URL-ish token as an absolute URL: ``//h/p`` and a bare ``h/p``
    read as https; trailing sentence punctuation is not part of it."""
    tok = tok.rstrip(_TRAIL)
    if tok.startswith("//"):
        return "https:" + tok
    if not tok.lower().startswith(("https://", "http://")):
        return "https://" + tok
    return tok


def undeclared_refs(text, doc):
    """Every token of ``text`` naming a dataset host whose URL is not
    declared (REQ-LB-337: the hygiene leg and ``_public_scan`` allow only
    declared prefixes). Returns the offending URLs, in order."""
    prefixes = declared_prefixes(doc)
    hosts = [h.lower() for h in doc.get("dataset_hosts", ())]
    out = []
    for m in _TOKEN_RE.finditer(text):
        tok = m.group(0)
        low = tok.lower()
        if not any(h in low for h in hosts):
            continue
        # an attribute prefix (href=, data-url=) is not part of the URL:
        # start at the first scheme; a token without one is read whole,
        # so a look-alike subdomain never matches a declared prefix
        cuts = [i for i in (low.find("https://"), low.find("http://"),
                            low.find("//")) if i >= 0]
        cut = min(cuts) if cuts else 0
        if any(h in low[:cut] for h in hosts):
            cut = 0  # a dataset host before the scheme: judge it whole
        url = _normalize(tok[cut:])
        if not is_declared(url, prefixes):
            out.append(url)
    return out
