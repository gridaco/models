"""Offline coverage of the Codex CLI release proposal."""

import tomllib

import pytest

import update_codex_client as codex

CARD = """label = "Codex"
source_url = "https://learn.chatgpt.com/docs/auth"

[models."gpt-6.3-astra"]
canonical_model_id = "openai/gpt-6.3-astra"
source_url = "https://example.com/selector"
minimal_client_version = "0.177.0"
"""


@pytest.fixture
def card(tmp_path):
    path = tmp_path / "openai-codex.toml"
    path.write_text(CARD, encoding="utf-8")
    return path


def upstream(monkeypatch, version="0.177.4", **overrides):
    responses = {
        codex.RELEASE: {
            "draft": False,
            "prerelease": False,
            "tag_name": f"rust-v{version}",
            "html_url": f"https://github.com/openai/codex/releases/tag/rust-v{version}",
            **overrides,
        },
        codex.PACKAGE: {"name": "@openai/codex", "version": version},
    }
    monkeypatch.setattr(codex, "fetch", responses.__getitem__)


def test_patch_only_release_and_duplicate_run(card, monkeypatch):
    upstream(monkeypatch)
    assert codex.update(card) == "0.177.4"
    upstream(monkeypatch, "0.177.10")
    assert codex.update(card) == "0.177.10"
    proposed = card.read_text()
    assert tomllib.loads(proposed) == {
        **tomllib.loads(CARD),
        "client_version": {
            "version": "0.177.10",
            "source_url": "https://github.com/openai/codex/releases/tag/rust-v0.177.10",
        },
    }
    assert codex.update(card) is None
    assert card.read_text() == proposed


@pytest.mark.parametrize("data", [
    {"prerelease": True},
    {"draft": True},
    {"tag_name": "rust-v0.178.0"},
    {"html_url": "https://example.com/other"},
    {"version": "0.177.5-alpha.1"},
    {"version": "0.177.03"},
    {"version": "0.177.3"},
    {"version": None},
])
def test_reject_uncertain_or_older_release(card, monkeypatch, data):
    upstream(monkeypatch)
    codex.update(card)
    previous = card.read_bytes()
    upstream(monkeypatch, **data)
    with pytest.raises(ValueError):
        codex.update(card)
    assert card.read_bytes() == previous


def test_failed_fetch_preserves_card(card, monkeypatch):
    def outage(url):
        raise TimeoutError

    upstream(monkeypatch)
    codex.update(card)
    previous = card.read_bytes()
    monkeypatch.setattr(codex, "fetch", outage)
    with pytest.raises(TimeoutError):
        codex.update(card)
    assert card.read_bytes() == previous
