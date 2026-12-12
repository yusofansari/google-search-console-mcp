"""Write tools for the Search Console connector with write access (/mcp/gsc-full),
2026-12-12. Same two-step guard as the Google Ads write tools:

  1. Without confirm_token: read the live state, check rights and inputs, return a
     preview and a one-time confirm_token (10 min, bound to this connection and the
     exact arguments). Nothing is changed.
  2. With that token, after the user said yes: re-read the state, refuse if it
     changed since the preview, then make the change once.

Every preview and change is kept in gsc_changes. At most 25 changes per connection
per 24 h. The Search Console API has no "validate only" mode, so the preview checks
what it can itself (property rights, sitemap URL inside the property, the sitemap
answers and looks like a sitemap).
"""

import json
import re
import secrets
import time
import urllib.parse

import httpx
from googleapiclient.errors import HttpError
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.types import ToolAnnotations

from shared import database as db
from shared.config import BRAND_NAME

_UA_BRAND = BRAND_NAME.replace(" ", "")

CONFIRM_TTL_SECONDS = 600
MAX_CHANGES_PER_DAY = 25
WRITE_RIGHTS = {"siteOwner", "siteFullUser"}

WRITE_ANNOTATIONS = ToolAnnotations(readOnlyHint=False, destructiveHint=True,
                                    idempotentHint=False, openWorldHint=True)

WRITE_DOC = (
    "WRITE TOOL: changes the user's Google Search Console account. Works in two steps. "
    "Step 1: call it WITHOUT confirm_token; nothing is changed, you get a preview and a "
    "confirm_token. Show the preview to the user in plain words and ask for an explicit "
    "yes. Step 2: only after the user clearly approves, call it again with exactly the "
    "same arguments plus confirm_token. Never confirm on the user's behalf, never confirm "
    "in the same turn as the preview, and never reuse a token."
)


class Refuse(Exception):
    """A change we will not make; the message is shown to the assistant."""


def _table():
    with db.db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS gsc_changes (
            id INTEGER PRIMARY KEY AUTOINCREMENT, confirm_token TEXT UNIQUE,
            mcp_client_id TEXT, user_email TEXT, site_url TEXT, tool_name TEXT,
            arguments TEXT, before_json TEXT, after_json TEXT, fingerprint TEXT,
            status TEXT, error TEXT, result_json TEXT,
            created_at REAL DEFAULT (unixepoch()), expires_at REAL, executed_at REAL)""")


def _owner():
    at = get_access_token()
    if not at:
        raise PermissionError("Not authenticated. Please reconnect the MCP server to authorize.")
    row = db.get_mcp_token(at.token) or {}
    return row.get("mcp_client_id") or "", row.get("user_email") or ""


def _set(row_id, status, **cols):
    fields = ", ".join(["status = ?"] + [f"{k} = ?" for k in cols])
    with db.db() as conn:
        conn.execute(f"UPDATE gsc_changes SET {fields} WHERE id = ?", (status, *cols.values(), row_id))


def _not_executed(reason):
    return {"status": "not_executed", "reason": reason,
            "next_step": "Nothing was changed. Call the tool again without confirm_token for a "
                         "fresh preview, show it to the user and ask again."}


def _http_error(e: HttpError) -> str:
    try:
        return json.loads(e.content)["error"]["message"]
    except Exception:
        return str(e)[:300]


def run_guarded(tool, args, site_url, confirm_token, plan_fn) -> dict:
    """plan_fn() → dict: summary, before, after, warnings, fingerprint,
    execute() → dict, undo; or noop=True."""
    try:
        _table()
        client_id, email = _owner()
        args_json = json.dumps(args, sort_keys=True)
        token = (confirm_token or "").strip()
        row = None
        if token:
            with db.db() as conn:
                r = conn.execute("SELECT * FROM gsc_changes WHERE confirm_token = ?", (token,)).fetchone()
            row = dict(r) if r else None
            if not row or row["mcp_client_id"] != client_id:
                return _not_executed("Unknown confirm_token.")
            if row["status"] != "pending":
                return _not_executed(f"This confirm_token was already used ({row['status']}).")
            if row["tool_name"] != tool or row["arguments"] != args_json:
                return _not_executed("The arguments differ from the preview this token belongs to.")
            if row["expires_at"] < time.time():
                _set(row["id"], "expired")
                return _not_executed("The confirm_token expired (10 minutes).")
        with db.db() as conn:
            done = conn.execute("SELECT COUNT(*) FROM gsc_changes WHERE mcp_client_id = ? AND "
                                "status = 'done' AND executed_at >= ?",
                                (client_id, time.time() - 86400)).fetchone()[0]
        if done >= MAX_CHANGES_PER_DAY:
            raise Refuse(f"Safety limit: at most {MAX_CHANGES_PER_DAY} changes per connection in "
                         "24 hours. Please continue in Search Console.")

        plan = plan_fn()
        if plan.get("noop"):
            if row:
                _set(row["id"], "stale", error="already in the requested state")
            return {"status": "no_change_needed", "summary": plan["summary"]}
        fp = json.dumps(plan["fingerprint"], sort_keys=True, default=str)

        if not row:
            new = secrets.token_urlsafe(18)
            with db.db() as conn:
                conn.execute("""INSERT INTO gsc_changes (confirm_token, mcp_client_id, user_email,
                    site_url, tool_name, arguments, before_json, after_json, fingerprint, status,
                    expires_at) VALUES (?,?,?,?,?,?,?,?,?, 'pending', ?)""",
                    (new, client_id, email, site_url, tool, args_json,
                     json.dumps(plan["before"], default=str), json.dumps(plan["after"], default=str),
                     fp, time.time() + CONFIRM_TTL_SECONDS))
            return {"status": "confirmation_required", "nothing_changed_yet": True,
                    "summary": plan["summary"], "before": plan["before"], "after": plan["after"],
                    "warnings": plan.get("warnings", []), "confirm_token": new,
                    "expires_in_seconds": CONFIRM_TTL_SECONDS,
                    "instructions": "Show the summary, before/after and warnings to the user and ask "
                                    "for an explicit yes. Only after they approve, call this tool again "
                                    "with the same arguments and this confirm_token."}

        if fp != row["fingerprint"]:
            _set(row["id"], "stale", error="state changed since preview")
            return _not_executed("The property changed since the preview.")
        with db.db() as conn:
            claimed = conn.execute("UPDATE gsc_changes SET status = 'executing' WHERE id = ? AND "
                                   "status = 'pending'", (row["id"],)).rowcount == 1
        if not claimed:
            return _not_executed("This confirm_token was already used.")
        try:
            result = plan["execute"]()
        except HttpError as e:
            _set(row["id"], "failed", error=_http_error(e)[:1000], executed_at=time.time())
            return {"status": "error", "nothing_changed": True, "error": _http_error(e)}
        _set(row["id"], "done", executed_at=time.time(),
             result_json=json.dumps({"result": result, "undo": plan.get("undo")}, default=str))
        return {"status": "done", "summary": plan["summary"], "before": plan["before"],
                "after": plan["after"], "result": result, "undo": plan.get("undo")}
    except Refuse as e:
        return {"status": "refused", "nothing_changed": True, "reason": str(e)}
    except HttpError as e:
        return {"status": "error", "nothing_changed": True, "error": _http_error(e)}


# ─── helpers ──────────────────────────────────────────────────────────────────

_DOMAIN_RE = re.compile(r"^(?=.{4,253}$)([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z0-9-]{2,63}$")


def clean_property(site_url: str) -> str:
    s = (site_url or "").strip()
    if s.lower().startswith("sc-domain:"):
        d = s[10:].strip().lower().rstrip(".")
        if not _DOMAIN_RE.match(d):
            raise Refuse("site_url must be sc-domain:example.com or a URL prefix like https://www.example.com/")
        return "sc-domain:" + d
    u = urllib.parse.urlparse(s)
    if u.scheme not in ("http", "https") or not u.hostname or u.query or u.fragment:
        raise Refuse("site_url must be sc-domain:example.com or a URL prefix like https://www.example.com/")
    path = u.path or "/"
    if not path.endswith("/"):
        path += "/"
    return f"{u.scheme}://{u.netloc.lower()}{path}"


def sitemap_in_property(prop: str, sitemap_url: str) -> str:
    u = urllib.parse.urlparse((sitemap_url or "").strip())
    if u.scheme not in ("http", "https") or not u.hostname:
        raise Refuse("sitemap_url must be a full http(s) URL, e.g. https://www.example.com/sitemap.xml")
    host = u.hostname.lower()
    if prop.startswith("sc-domain:"):
        d = prop[10:]
        if host != d and not host.endswith("." + d):
            raise Refuse(f"The sitemap must be on {d} or one of its subdomains for this property.")
    elif not sitemap_url.strip().startswith(prop):
        raise Refuse(f"For a URL-prefix property the sitemap must start with {prop}")
    return sitemap_url.strip()


def property_right(service, prop: str) -> str:
    sites = {s["siteUrl"]: s.get("permissionLevel") for s in
             service.sites().list().execute().get("siteEntry", [])}
    if prop not in sites:
        raise Refuse(f"{prop} is not in this Google account's Search Console. Use list_sites.")
    return sites[prop]


def probe_sitemap(url: str) -> tuple[dict, list]:
    """Fetch the sitemap from our server: status, type, size, and warnings."""
    warnings = []
    info = {}
    try:
        with httpx.Client(follow_redirects=True, timeout=12,
                          headers={"User-Agent": f"{_UA_BRAND}-MCP sitemap check"}) as c:
            with c.stream("GET", url) as r:
                head = b""
                for chunk in r.iter_bytes():
                    head += chunk
                    if len(head) > 65536:
                        break
                info = {"http_status": r.status_code, "content_type": r.headers.get("content-type", ""),
                        "final_url": str(r.url)}
        text = head.decode("utf-8", "ignore").lower()
        if info["http_status"] != 200:
            warnings.append(f"The sitemap URL answered HTTP {info['http_status']} to us; Google "
                            "will report an error unless it answers 200.")
        elif not any(k in text for k in ("<urlset", "<sitemapindex", "<rss", "<feed")) \
                and "text/plain" not in info["content_type"]:
            warnings.append("The URL does not look like an XML/RSS/text sitemap.")
        if info.get("final_url") and info["final_url"] != url:
            warnings.append(f"The URL redirects to {info['final_url']}.")
    except Exception as e:  # noqa: BLE001
        warnings.append(f"We could not fetch the sitemap ({type(e).__name__}); Google may not either.")
    return info, warnings


def report_link(prop: str) -> str:
    return ("https://search.google.com/search-console/sitemaps?resource_id="
            + urllib.parse.quote(prop, safe=""))


# ─── tools ────────────────────────────────────────────────────────────────────

def register(mcp, service_factory):
    for name in ("submit_sitemap", "delete_sitemap"):   # read-only stubs of /mcp/gsc
        try:
            mcp._tool_manager.remove_tool(name)
        except Exception:
            pass

    def submit_sitemap(site_url: str, sitemap_url: str, confirm_token: str = "") -> dict:
        """Submit (or resubmit) a sitemap to Google for a Search Console property, so
        Google reads it again. sitemap_url must be inside the property."""
        args = {"site_url": site_url, "sitemap_url": sitemap_url}

        def plan():
            prop = clean_property(site_url)
            sm = sitemap_in_property(prop, sitemap_url)
            svc = service_factory()
            right = property_right(svc, prop)
            if right not in WRITE_RIGHTS:
                raise Refuse(f"Your access to {prop} is {right}; submitting a sitemap needs owner "
                             "or full user access.")
            try:
                cur = svc.sitemaps().get(siteUrl=prop, feedpath=sm).execute()
            except HttpError as e:
                if getattr(e, "status_code", None) != 404 and getattr(e.resp, "status", 0) != 404:
                    raise
                cur = None
            info, warnings = probe_sitemap(sm)
            before = ({"submitted": True, "last_submitted": cur.get("lastSubmitted"),
                       "last_downloaded": cur.get("lastDownloaded"), "errors": cur.get("errors"),
                       "warnings": cur.get("warnings")} if cur else {"submitted": False})
            return {
                "summary": ("Resubmit" if cur else "Submit") + f" sitemap {sm} for {prop}.",
                "before": before, "after": {"submitted": True, "check": info},
                "warnings": warnings + ["Google reads the sitemap again; it does not guarantee "
                                        "indexing of its URLs."],
                "fingerprint": {"last_submitted": cur.get("lastSubmitted") if cur else None},
                "execute": lambda: (svc.sitemaps().submit(siteUrl=prop, feedpath=sm).execute(),
                                    {"submitted": sm, "report": report_link(prop)})[1],
                "undo": {"tool": "delete_sitemap", "arguments": {"site_url": prop, "sitemap_url": sm},
                         "note": "Undo also needs the two-step confirmation."},
            }
        return run_guarded("submit_sitemap", args, site_url, confirm_token, plan)

    def delete_sitemap(site_url: str, sitemap_url: str, confirm_token: str = "") -> dict:
        """Remove a submitted sitemap from a Search Console property (Search Console stops
        reporting on it; pages already indexed are not removed from Google)."""
        args = {"site_url": site_url, "sitemap_url": sitemap_url}

        def plan():
            prop = clean_property(site_url)
            sm = (sitemap_url or "").strip()
            svc = service_factory()
            right = property_right(svc, prop)
            if right not in WRITE_RIGHTS:
                raise Refuse(f"Your access to {prop} is {right}; removing a sitemap needs owner "
                             "or full user access.")
            listed = {s["path"]: s for s in
                      svc.sitemaps().list(siteUrl=prop).execute().get("sitemap", [])}
            if sm not in listed:
                return {"noop": True, "summary": f"{sm} is not a submitted sitemap of {prop}."}
            cur = listed[sm]
            return {
                "summary": f"Remove sitemap {sm} from {prop}.",
                "before": {"submitted": True, "last_submitted": cur.get("lastSubmitted"),
                           "contents": cur.get("contents"), "errors": cur.get("errors")},
                "after": {"submitted": False},
                "warnings": ["Search Console stops reporting on this sitemap. Pages already indexed "
                             "stay in Google; Google may still find the file via robots.txt."],
                "fingerprint": {"last_submitted": cur.get("lastSubmitted")},
                "execute": lambda: (svc.sitemaps().delete(siteUrl=prop, feedpath=sm).execute(),
                                    {"removed": sm})[1],
                "undo": {"tool": "submit_sitemap", "arguments": {"site_url": prop, "sitemap_url": sm},
                         "note": "Undo also needs the two-step confirmation."},
            }
        return run_guarded("delete_sitemap", args, site_url, confirm_token, plan)

    def add_site(site_url: str, confirm_token: str = "") -> dict:
        """Add a property to the user's Search Console (sc-domain:example.com or a URL prefix).
        It starts unverified: the user verifies ownership in Search Console to see data."""
        args = {"site_url": site_url}

        def plan():
            prop = clean_property(site_url)
            svc = service_factory()
            sites = {s["siteUrl"]: s.get("permissionLevel") for s in
                     svc.sites().list().execute().get("siteEntry", [])}
            if prop in sites:
                return {"noop": True, "summary": f"{prop} is already in your Search Console "
                                                 f"({sites[prop]})."}
            return {
                "summary": f"Add the property {prop} to your Search Console.",
                "before": {"in_account": False}, "after": {"in_account": True, "verified": False},
                "warnings": ["The property is added unverified. Verify it in Search Console "
                             "(DNS record for sc-domain, or HTML file/tag) before data appears."],
                "fingerprint": {"in_account": False},
                "execute": lambda: (svc.sites().add(siteUrl=prop).execute(),
                                    {"added": prop,
                                     "verify_at": "https://search.google.com/search-console/welcome"})[1],
                "undo": {"tool": "delete_site", "arguments": {"site_url": prop},
                         "note": "Undo also needs the two-step confirmation."},
            }
        return run_guarded("add_site", args, site_url, confirm_token, plan)

    def delete_site(site_url: str, confirm_token: str = "") -> dict:
        """Remove a property from the user's Search Console list."""
        args = {"site_url": site_url}

        def plan():
            prop = clean_property(site_url)
            svc = service_factory()
            sites = {s["siteUrl"]: s.get("permissionLevel") for s in
                     svc.sites().list().execute().get("siteEntry", [])}
            if prop not in sites:
                return {"noop": True, "summary": f"{prop} is not in your Search Console."}
            return {
                "summary": f"Remove the property {prop} from your Search Console.",
                "before": {"in_account": True, "access": sites[prop]},
                "after": {"in_account": False},
                "warnings": ["You lose access to this property's reports in Search Console. "
                             "Other owners and users keep theirs; Google keeps the data. To get it "
                             "back, add it again (and verify it if your own verification was "
                             "removed)."],
                "fingerprint": {"in_account": True, "access": sites[prop]},
                "execute": lambda: (svc.sites().delete(siteUrl=prop).execute(), {"removed": prop})[1],
                "undo": {"tool": "add_site", "arguments": {"site_url": prop},
                         "note": "Undo also needs the two-step confirmation."},
            }
        return run_guarded("delete_site", args, site_url, confirm_token, plan)

    for fn in (submit_sitemap, delete_sitemap, add_site, delete_site):
        fn.__doc__ = (fn.__doc__ or "").strip() + "\n\n" + WRITE_DOC
        mcp.tool(name=fn.__name__, annotations=WRITE_ANNOTATIONS)(fn)

    # everything else on this connector only reads
    for t in mcp._tool_manager.list_tools():
        if t.annotations is None:
            t.annotations = ToolAnnotations(readOnlyHint=True, openWorldHint=True)
