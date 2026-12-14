"""Propose a Codex CLI release on the authored agent card. Print only a changed version."""

import json
import re
import sys
import tomllib
from pathlib import Path
from urllib.request import urlopen

CARD = Path(__file__).resolve().parents[1] / "agents" / "openai-codex.toml"
RELEASE = "https://api.github.com/repos/openai/codex/releases/latest"
PACKAGE = "https://registry.npmjs.org/@openai%2fcodex/latest"


def codex_release_url(version: str) -> str:
    return f"https://github.com/openai/codex/releases/tag/rust-v{version}"


def components(version: str) -> tuple[int, ...]:
    if not isinstance(version, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Expected a stable major.minor.patch release")
    parts = tuple(map(int, version.split(".")))
    if ".".join(map(str, parts)) != version:
        raise ValueError("Unexpected leading zero in release")
    return parts


def fetch(url: str) -> dict:
    with urlopen(url, timeout=20) as response:
        data = json.load(response)
    if not isinstance(data, dict):
        raise ValueError(f"Expected an object from {url}")
    return data


def client_section(version: str) -> str:
    return f'[client_version]\nversion = "{version}"\nsource_url = "{codex_release_url(version)}"\n'


def update(card: Path) -> str | None:
    release, package = fetch(RELEASE), fetch(PACKAGE)
    version = package.get("version")
    candidate = components(version)
    if (
        package.get("name") != "@openai/codex"
        or release.get("tag_name") != f"rust-v{version}"
        or release.get("html_url") != codex_release_url(version)
        or release.get("draft") is not False
        or release.get("prerelease") is not False
    ):
        raise ValueError("Codex GitHub and npm must identify the same public stable release")

    text = card.read_text(encoding="utf-8")
    agent = tomllib.loads(text)
    current = agent.get("client_version")
    section = client_section(version)
    if current is None:
        # Keep the hand-reviewed selector tables and their source comments intact.
        index = text.index("\n[models.")
        updated = text[:index] + "\n" + section + text[index:]
    else:
        previous = components(current["version"])
        if candidate < previous:
            raise ValueError("Refusing to roll back the recorded Codex release")
        if candidate == previous:
            return None
        updated = text.replace(client_section(current["version"]), section, 1)
    agent["client_version"] = {"version": version, "source_url": codex_release_url(version)}
    if tomllib.loads(updated) != agent:
        raise ValueError("Unexpected Codex card layout")
    card.write_text(updated, encoding="utf-8")
    return version


if __name__ == "__main__":
    try:
        if version := update(CARD):
            print(version)
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Cannot update Codex client version: {error}")
