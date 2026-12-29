"""Offline checks of the written report, through the whole daily run with a made-up job board."""
import contextlib
import datetime as dt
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
        assert "Roles: 130 new, 0 still open." in text, text[:200]
        assert section(text, "Roles: new today").count("https://x/") == 130


def test_new_mark_lasts_the_whole_day():
    with workplace():
        report([offer(1)])
        text = report([offer(1), offer(2)])          # a second run on the same day
        assert "Roles: 2 new, 0 still open." in text, text[:200]
        run.TODAY += dt.timedelta(days=1)
        try:
            text = report([offer(1), offer(2), offer(3)])
        finally:
            run.TODAY -= dt.timedelta(days=1)
        assert "Roles: 1 new, 2 still open." in text, text[:200]
        assert "https://x/3)" in section(text, "Roles: new today")


def test_parallel_work_comes_first():
    with workplace():
        text = report([offer(1)])
        assert re.findall(r"^## (.*)", text, re.M) == [
            "Parallel work (alongside the current contract): new today", "Roles: new today",
            "Parallel work: still open", "Roles: still open", "What was read"], text[:600]
        assert text.index("Parallel work: 0 new") < text.index("Roles: 1 new"), text[:200]


def test_a_search_can_be_switched_off():
    with workplace():
        report([offer(1)])
        assert not os.path.exists("reports/lab")
        with open("profiles/lab.toml", encoding="utf-8") as f:
            text = f.read()
        with open("profiles/lab.toml", "w", encoding="utf-8") as f:
            f.write(text.replace("enabled = false", "enabled = true"))
        report([offer(1)])
        assert os.path.exists("reports/lab/latest.md")


def test_adzuna_offers_carry_its_label():
    with workplace():
        o = {**offer(1), "source": "adzuna", "url": "https://www.adzuna.pl/land/ad/1"}
        text = report([o, offer(2)])
        rows = [line for line in text.splitlines() if "| [Head of" in line]
        label = [r for r in rows if "[![Adzuna](/reports/adzuna.svg)](https://www.adzuna.pl)" in r]
        assert len(rows) == 2 and len(label) == 1 and "adzuna.pl/land/ad/1" in label[0], rows
        with open("reports/adzuna.svg", encoding="utf-8") as f:
            size = re.search(r'width="(\d+)" height="(\d+)"', f.read())
        assert int(size[1]) >= 116 and int(size[2]) >= 23, size


if __name__ == "__main__":
    test_adzuna_offers_carry_its_label()
    test_a_search_can_be_switched_off()
    test_parallel_work_comes_first()
    test_every_offer_is_shown()
    test_new_mark_lasts_the_whole_day()
    print("report checks passed")
