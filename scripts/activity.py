"""Refresh the portfolio from GitHub's API. Run from the repository root."""

import json
import os
import subprocess
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET


QUERY = """
query($login: String!, $search: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
  search(query: $search, type: ISSUE, first: 3) {
    nodes { ... on PullRequest { number url mergedAt repository { nameWithOwner } } }
  }
}
"""


def api(*args):
    result = subprocess.check_output(["gh", "api", *args], text=True)
    return json.loads(result)


def language_mix(login, profile_repo):
    sizes = Counter()
    pages = api(f"users/{login}/repos?type=owner&per_page=100", "--paginate", "--slurp")
    for page in pages:
        for repo in page:
            if repo["fork"] or repo["private"] or repo["name"].lower() == profile_repo.lower():
                continue
            sizes.update(api(f"repos/{repo['full_name']}/languages"))
    if not sizes:
        return "No language bytes reported yet."
    return " · ".join(
        f"{name} {size / sizes.total():.1%}" for name, size in sizes.most_common()
    )


def weekly_chart(weeks):
    days = [week["contributionDays"] for week in weeks[-12:]]
    counts = [sum(day["contributionCount"] for day in week) for week in days]
    peak = max(1, *counts)
    chart = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width="720",
                       height="160", viewBox="0 0 720 160", role="img")
    ET.SubElement(chart, "title").text = "Profile contributions by week"
    ET.SubElement(chart, "desc").text = ", ".join(
        f"{week[0]['date']}: {count}" for week, count in zip(days, counts)
    )
    ET.SubElement(chart, "rect", width="720", height="160", rx="12", fill="#0B1220")
    labels = ET.SubElement(chart, "g", {"font-family": "system-ui, sans-serif",
                                       "font-size": "17", "fill": "#F8FAFC"})
    ET.SubElement(labels, "text", x="22", y="29").text = "Contributions per week"
    for index, count in enumerate(counts):
        x = 22 + 57 * index
        height = round(60 * count / peak)
        bar = ET.SubElement(chart, "rect", x=str(x), y=str(116 - height), width="43",
                            height=str(max(2, height)), rx="2",
                            fill=("#334155" if not count else "#00D9FF" if count == peak else "#5688FF"))
        ET.SubElement(bar, "title").text = f"Week of {days[index][0]['date']}: {count}"
        if count:
            ET.SubElement(labels, "text", x=str(x), y=str(110 - height)).text = str(count)
    ET.SubElement(labels, "text", x="22", y="146").text = days[0][0]["date"]
    ET.SubElement(labels, "text", {"x": "694", "y": "146", "text-anchor": "end"}).text = (
        "Through " + days[-1][-1]["date"]
    )
    return ET.tostring(chart, encoding="unicode") + "\n"


def main():
    repository = os.environ.get("GITHUB_REPOSITORY") or subprocess.check_output(
        ["gh", "repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner"],
        text=True,
    ).strip()
    login, profile_repo = repository.split("/")
    data = api("graphql", "-f", f"query={QUERY}", "-f", f"login={login}", "-f",
               f"search=is:public is:pr is:merged author:{login} sort:updated-desc")["data"]
    collection = data["user"]["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    weeks = calendar["weeks"]
    first = weeks[0]["contributionDays"][0]["date"]
    last = weeks[-1]["contributionDays"][-1]["date"]
    recent = " · ".join(
        f"[{pr['repository']['nameWithOwner']}#{pr['number']}]({pr['url']})"
        for pr in data["search"]["nodes"]
    ) or "None in the public search results."
    report = f"""GitHub contribution window: **{first} → {last}**. Refreshed weekly.

**{calendar['totalContributions']:,}** profile contributions · **{collection['totalCommitContributions']:,}** commit contributions · **{collection['totalPullRequestContributions']:,}** pull requests opened

![Weekly contribution totals over the last twelve weeks, including the current week.](assets/activity.svg)

**Repository languages:** {language_mix(login, profile_repo)}. Measured by GitHub Linguist in bytes across my public, non-fork repositories, excluding this profile. Collaborative work appears separately above.

**Recently updated, merged PRs:** {recent}
"""
    readme = Path("README.md")
    start, end = "<!-- activity:start -->", "<!-- activity:end -->"
    current = readme.read_text()
    if current.count(start) != 1 or current.count(end) != 1:
        raise ValueError("Expected one activity section")
    before, after_start = current.split(start)
    _, after = after_start.split(end)
    chart = weekly_chart(weeks)
    Path("assets/activity.svg").write_text(chart)
    readme.write_text(f"{before}{start}\n{report}{end}{after}")


if __name__ == "__main__":
    main()
