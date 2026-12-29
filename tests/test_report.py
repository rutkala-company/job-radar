"""Offline checks of the written report, through the whole daily run with a made-up job board."""
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile

from radar import feeds, run
from radar.text import job

HERE = os.getcwd()


def offer(n):
    return job("t", f"Company {n}", n, "Head of Business Intelligence", "Remote, Poland", f"https://x/{n}",
               text="Power BI and analytics for the whole company.", remote=True)


@contextlib.contextmanager
def workplace():
    """An empty folder with the real search profiles."""
    folder = tempfile.mkdtemp()
    shutil.copy("profile.toml", folder)
    shutil.copytree("profiles", os.path.join(folder, "profiles"))
    os.chdir(folder)
    try:
        yield
    finally:
        os.chdir(HERE)
        shutil.rmtree(folder)
        feeds.FEEDS.pop("made-up", None)


def report(offers):
    """One daily run that finds these offers; the text of its report."""
    feeds.FEEDS["made-up"] = lambda: offers
    sys.argv = ["run", "--sites", "", "--feeds", "made-up", "--no-lake"]
    with contextlib.redirect_stdout(io.StringIO()):
        run.main()
    with open("reports/latest.md", encoding="utf-8") as f:
        return f.read()


def section(text, title):
    return re.search(rf"^## {title}\n(.*?)(?=^## )", text, re.M | re.S).group(1)


def test_every_offer_is_shown():
    with workplace():
        text = report([offer(n) for n in range(130)])
        assert "**Roles: 130 new, 0 still open." in text, text[:200]
        assert section(text, "Roles: new today").count("https://x/") == 130


if __name__ == "__main__":
    test_every_offer_is_shown()
    print("report checks passed")
