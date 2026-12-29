"""Small polite HTTP helper. It reads an address only when the site's robots.txt leaves it open."""
import gzip
import json
import time
import urllib.error
import urllib.request

from lab_parts import robots

UA = "job-radar/1.0 (personal job search; contact via GitHub rutkala)"
ROBOTS = robots.Robots("job-radar", UA)

# Addresses read although robots.txt closes them, because the site itself offers them to programs.
# To let a closed source back in, add the start of its address here with the reason.
ROBOTS_ANYWAY = {
    "https://index.commoncrawl.org/CC-MAIN-":
        "the file itself says that it is for crawlers and does not mean one should not talk to the CDX API",
    "https://remotive.com/api/remote-jobs":
        "public API with its own terms: github.com/remotive-com/remote-jobs-api (at most 4 reads a day)",
    "https://api.adzuna.com/v1/api/":
        "API used with our own key under developer.adzuna.com/docs/terms_of_service (allows a personal job search)",
}


class Gone(Exception):
    """The address does not exist (404/410): the company left this site."""


class Throttled(Exception):
    """The site asked us to slow down (429)."""


class Refused(Exception):
    """This one address is not public (401/403)."""


class Closed(Exception):
    """The site's robots.txt closes this address to programs like this one."""


def check_robots(url):
    if url.startswith(tuple(ROBOTS_ANYWAY)):
        return
    try:
        ROBOTS.check(url)
    except robots.Disallowed as e:
        if e.reason == "robots.txt answered 429":
            raise Throttled(str(e)) from e
        if e.reason.startswith("robots.txt answered"):   # 500 and more: no rules to go by, so not read now
            raise RuntimeError(str(e)) from e
        raise Closed(str(e)) from e


class _Follow(urllib.request.HTTPRedirectHandler):
    """A redirect may lead to another site, which has its own robots.txt."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_robots(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


_opener = urllib.request.build_opener(_Follow)


def get(url, timeout=25, retries=2, data=None, headers=None):
    hdrs = {"User-Agent": UA, "Accept-Encoding": "gzip", "Accept": "*/*"}
    hdrs.update(headers or {})
    last = None
    for attempt in range(retries + 1):
        try:
            check_robots(url)
            req = urllib.request.Request(url, data=data, headers=hdrs)
            with _opener.open(req, timeout=timeout) as r:
                body = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    body = gzip.decompress(body)
                return body
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                raise Gone(url)
            if e.code == 429:
                raise Throttled(f"429 {url}")
            if e.code in (401, 403):
                raise Refused(url)
            last = e
        except (Closed, Throttled):
            raise
        except Exception as e:  # timeouts, resets
            last = e
        time.sleep(1.5 * (attempt + 1))
    raise last


def get_json(url, **kw):
    return json.loads(get(url, **kw).decode("utf-8", "replace"))
