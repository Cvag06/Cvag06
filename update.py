import datetime
import html
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path


USER = "cvag06"
BIRTHDAY = os.environ.get("BIRTHDAY", "")  # GitHub Actions secret
API_BASE_URL = "https://api.github.com"
MAX_STATS_ATTEMPTS = 7

ART = (
    "                                .:xxxxxxxx:.\n"
    "                             .xxxxxxxxxxxxxxxx.\n"
    "                            :xxxxxxxxxxxxxxxxxxx:.\n"
    "                           .xxxxxxxxxxxxxxxxxxxxxxx:\n"
    "                          :xxxxxxxxxxxxxxxxxxxxxxxxx:\n"
    "                          xxxxxxxxxxxxxxxxxxxxxxxxxxX:\n"
    "                          xxx:::xxxxxxxx::::xxxxxxxxx:\n"
    "                         .xx:   ::xxxxx:     :xxxxxxxx\n"
    "                         :xx  x.  xxxx:  xx.  xxxxxxxx\n"
    "                         :xx xxx  xxxx: xxxx  :xxxxxxx\n"
    "                         'xx 'xx  xxxx:. xx'  xxxxxxxx\n"
    "                          xx ::::::xx:::::.   xxxxxxxx\n"
    "                          xx:::::.::::.:::::::xxxxxxxx\n"
    "                          :x'::::'::::':::::':xxxxxxxxx.\n"
    "                          :xx.::::::::::::'   xxxxxxxxxx\n"
    "                          :xx: '::::::::'     :xxxxxxxxxx.\n"
    "                         .xx     '::::'        'xxxxxxxxxx.\n"
    "                       .xxxx                     'xxxxxxxxx.\n"
    "                     .xxxx                         'xxxxxxxxx.\n"
    "                   .xxxxx:                          xxxxxxxxxx.\n"
    "                  .xxxxx:'                          xxxxxxxxxxx.\n"
    "                 .xxxxxx:::.           .       ..:::_xxxxxxxxxxx:.\n"
    "                .xxxxxxx''      ':::''            ''::xxxxxxxxxxxx.\n"
    "                xxxxxx            :                  '::xxxxxxxxxxxx\n"
    "               :xxxx:'            :                    'xxxxxxxxxxxx:\n"
    "              .xxxxx              :                     ::xxxxxxxxxxxx\n"
    "              xxxx:'                                    ::xxxxxxxxxxxx\n"
    "              xxxx               .                      ::xxxxxxxxxxxx.\n"
    "          .:xxxxxx               :                      ::xxxxxxxxxxxx::\n"
    "          xxxxxxxx               :                      ::xxxxxxxxxxxxx:\n"
    "          xxxxxxxx               :                      ::xxxxxxxxxxxxx:\n"
    "          ':xxxxxx               '                      ::xxxxxxxxxxxx:'\n"
    "            .:. xx:.                                   .:xxxxxxxxxxxxx'\n"
    "          ::::::.'xx:.            :                  .:: xxxxxxxxxxx':\n"
    "  .:::::::::::::::.'xxxx.                            ::::'xxxxxxxx':::.\n"
    "  ::::::::::::::::::.'xxxxx                          :::::.'.xx.'::::::.\n"
    "  ::::::::::::::::::::.'xxxx:.                       :::::::.'':::::::::\n"
    "  ':::::::::::::::::::::.'xx:'                     .'::::::::::::::::::::..\n"
    "    :::::::::::::::::::::.'xx                    .:: :::::::::::::::::::::::\n"
    "  .:::::::::::::::::::::::. xx               .::xxxx :::::::::::::::::::::::\n"
    "  :::::::::::::::::::::::::.'xxx..        .::xxxxxxx ::::::::::::::::::::'\n"
    "  '::::::::::::::::::::::::: xxxxxxxxxxxxxxxxxxxxxxx :::::::::::::::::'\n"
    "    '::::::::::::::::::::::: xxxxxxxxxxxxxxxxxxxxxxx :::::::::::::::'\n"
    "        ':::::::::::::::::::_xxxxxx::'''::xxxxxxxxxx '::::::::::::'\n"
    "             '':.::::::::::'                        `._'::::::'' "
)

GLYPHS = {
    "'": "M702 1493V938H528V1493Z",
    ".": "M489 305H741V0H489Z",
    ":": "M489 1063H741V760H489ZM489 305H741V0H489Z",
    "X": "M86 1493H303L631 930L965 1493H1182L735 791L1214 0H997L631 643L236 0H18L518 791Z",
    "_": "M1233 -403V-483H0V-403Z",
    "`": "M477 1638 758 1262H604L279 1638Z",
    "x": "M1118 1120 717 584 1157 0H944L616 449L289 0H76L516 584L115 1120H319L616 715L911 1120Z",
}


def fetch(path):
    """Fetch and decode a JSON response from the GitHub API."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-fastfetch",
    }

    github_token = os.getenv("GITHUB_TOKEN")
    if github_token:
        headers["Authorization"] = f"Bearer {github_token}"

    request = urllib.request.Request(
        f"{API_BASE_URL}{path}",
        headers=headers,
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def calculate_age():
    """Return the configured age, or a suitable default for the preview."""
    if not BIRTHDAY:
        return "20 years" if os.getenv("PREVIEW") == "1" else "Not set"

    birthday = datetime.date.fromisoformat(BIRTHDAY)
    today = datetime.datetime.now(datetime.timezone.utc).date()
    age = today.year - birthday.year
    age -= (today.month, today.day) < (birthday.month, birthday.day)
    return f"{age} years"


def generate(stats):
    """Build the profile SVG and write it next to this script."""
    output = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1050" height="650" '
        'viewBox="0 0 1050 650" role="img" '
        'aria-label="cvag06 Fastfetch profile">'
        '<rect width="1050" height="650" rx="12" fill="#0d1117"/>'
        '<rect x="0.5" y="0.5" width="1049" height="649" rx="12" '
        'fill="none" stroke="#30363d"/>'
        '<g font-family="monospace" xml:space="preserve">'
    ]

    def add_text(x, y, text, color="#c9d1d9", size=16):
        escaped_text = html.escape(str(text))
        output.append(
            f'<text x="{x}" y="{y}" fill="{color}" '
            f'font-size="{size}">{escaped_text}</text>'
        )

    add_text(24, 34, "cvag06@cachyos:~$", "#7ee787")

    for index, character in enumerate("fastfetch"):
        start_time = (index + 1) * 0.08
        output.append(
            f'<text x="{205 + index * 9.64:.2f}" y="34" '
            f'fill="#c9d1d9" font-size="16">{character}'
            '<animate attributeName="opacity" values="0;0;1;1" '
            f'keyTimes="0;{start_time:.2f};{start_time:.2f};1" '
            'dur="1s" calcMode="discrete" fill="freeze"/></text>'
        )

    output.append(
        '<g transform="translate(0 45)">'
        '<animate attributeName="opacity" values="0;0;1;1" '
        'keyTimes="0;0.85;0.85;1" dur="1s" calcMode="discrete" '
        'fill="freeze"/>'
    )
    output.append('<g fill="#a5b0bd">')

    for row, line in enumerate(ART.splitlines()):
        for column, character in enumerate(line):
            glyph = GLYPHS.get(character)
            if glyph:
                x_position = 18 + column * 5.75
                y_position = 65 + row * 10.0
                output.append(
                    f'<path transform="translate({x_position:.3f} '
                    f'{y_position:.3f}) scale(0.00468 -0.00468)" '
                    f'd="{glyph}"/>'
                )

    output.append("</g>")

    x_position = 480
    add_text(x_position, 76, "cvag06@github", "#79c0ff", 22)
    output.append(
        '<path d="M480 92H1020 M480 302H1020" stroke="#30363d"/>'
    )

    profile_rows = [
        ("OS", "CachyOS"),
        ("Age", calculate_age()),
        ("Editor", "VS Code, IntelliJ"),
        ("Languages", "Python, Rust, C++, TS, Java"),
        ("Interests", "Gaming, Networking, Programming"),
    ]

    for index, (label, value) in enumerate(profile_rows):
        y_position = 128 + index * 34
        add_text(x_position, y_position, label, "#79c0ff")
        add_text(620, y_position, value)

    add_text(x_position, 333, "GitHub stats", "#79c0ff", 19)

    for index, (label, value) in enumerate(stats.items()):
        y_position = 365 + index * 32
        add_text(x_position, y_position, label, "#79c0ff")
        add_text(620, y_position, value)

    palette = [
        "#484f58",
        "#ff7b72",
        "#7ee787",
        "#e3b341",
        "#79c0ff",
        "#d2a8ff",
        "#76e3ea",
        "#f0f6fc",
    ]
    for index, color in enumerate(palette):
        output.append(
            f'<rect x="{x_position + index * 28}" y="520" width="24" '
            f'height="15" rx="2" fill="{color}"/>'
        )

    output.append("</g>")
    output.append(
        '<g><animate attributeName="opacity" values="0;0;1;1" '
        'keyTimes="0;0.9;0.9;1" dur="1s" calcMode="discrete" '
        'fill="freeze"/>'
    )
    add_text(24, 625, "cvag06@cachyos:~$", "#7ee787")
    output.append(
        '<rect x="205" y="611" width="9" height="17" fill="#c9d1d9">'
        '<animate attributeName="opacity" values="1;0" dur="1s" '
        'calcMode="discrete" repeatCount="indefinite"/></rect></g>'
    )
    output.append("</g></svg>")

    svg_path = Path(__file__).with_name("fastfetch.svg")
    svg_path.write_text("\n".join(output), encoding="utf-8")


def contribution_stats(repositories):
    """Calculate commit and line-change totals for the user's repositories."""
    commits = 0
    lines_added = 0
    lines_deleted = 0
    lines_available = True

    for repository in repositories:
        if repository["fork"] or repository.get("size", 0) == 0:
            continue

        path = f"/repos/{repository['full_name']}/stats/contributors"
        contributor_data = None

        for attempt in range(MAX_STATS_ATTEMPTS):
            try:
                result = fetch(path)
                if isinstance(result, list):
                    contributor_data = result
                    break
            except (urllib.error.HTTPError, json.JSONDecodeError):
                # GitHub may not have computed the statistics yet.
                pass

            if attempt < MAX_STATS_ATTEMPTS - 1:
                time.sleep(2**attempt)

        if contributor_data is None:
            raise RuntimeError(
                "Contributor statistics unavailable for "
                f"{repository['full_name']}"
            )

        for contributor in contributor_data:
            author = contributor.get("author") or {}
            if author.get("login", "").lower() != USER.lower():
                continue

            commits += contributor["total"]

            for week in contributor["weeks"]:
                lines_added += week["a"]
                lines_deleted += week["d"]

            has_line_stats = any(
                week["a"] or week["d"] for week in contributor["weeks"]
            )
            if contributor["total"] and not has_line_stats:
                lines_available = False

    formatted_commits = f"{commits:,}"
    if not lines_available:
        formatted_lines = "Unavailable"
    else:
        formatted_lines = (
            f"{lines_added:,} added / {lines_deleted:,} deleted"
        )

    return formatted_commits, formatted_lines


def main():
    if os.getenv("PREVIEW") == "1":
        preview_stats = dict.fromkeys(
            ["Repos", "Stars", "Followers", "Commits", "Lines of code"],
            "Pending update",
        )
        generate(preview_stats)
        return

    profile = fetch(f"/users/{USER}")
    total_stars = 0
    page = 1
    all_repositories = []

    while True:
        repositories = fetch(
            f"/users/{USER}/repos?per_page=100&page={page}&type=owner"
        )
        all_repositories.extend(repositories)
        total_stars += sum(
            repository["stargazers_count"] for repository in repositories
        )

        if len(repositories) < 100:
            break

        page += 1

    commits, lines = contribution_stats(all_repositories)
    generate(
        {
            "Repos": profile["public_repos"],
            "Stars": total_stars,
            "Followers": profile["followers"],
            "Commits": commits,
            "Lines of code": lines,
        }
    )


if __name__ == "__main__":
    main()