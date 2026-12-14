from __future__ import annotations

from pathlib import Path

import httpx
import pytest
import yaml

from tools.scripts.release import beta_images


def test_beta_workflow_covers_only_the_eleven_deployed_services() -> None:
    jobs = yaml.safe_load(Path(".github/workflows/beta-artifacts.yml").read_text(encoding="utf-8"))["jobs"]
    groups = jobs["images"]["strategy"]["matrix"]["services"]
    services = yaml.safe_load(beta_images.VALUES.read_text(encoding="utf-8"))["global"]["images"]["services"]
    assert len(services) == 11
    assert sorted(" ".join(groups).split()) == sorted(services)
    assert jobs["images"]["needs"] == jobs["packages"]["needs"] == "source"
    assert set(jobs["inspect"]["needs"]) == {"images", "packages"}


def test_beta_push_skips_existing_tags_and_fails_closed(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    tag = "v1.2.3-beta"
    config = yaml.safe_load(beta_images.VALUES.read_text(encoding="utf-8"))
    config["global"]["images"]["tag"] = tag
    values = tmp_path / "values.yaml"
    values.write_text(yaml.safe_dump(config), encoding="utf-8")
    monkeypatch.setattr(beta_images, "VALUES", values)
    monkeypatch.setenv("TAG", f"agentxctl-{tag}")
    calls = []
    monkeypatch.setattr(beta_images.subprocess, "run", lambda command, check: calls.append(command))
    codes = iter([200, 404, 200, 503])

    def lookup(url: str, timeout: int) -> httpx.Response:
        return httpx.Response(next(codes), request=httpx.Request("GET", url))

    monkeypatch.setattr(beta_images.httpx, "get", lookup)
    beta_images.build(["web-console", "agentx-doctor"])
    assert calls[0][-2:] == ["--service", "agentx-doctor"]
    assert "web-console" not in calls[0]
    beta_images.build(["web-console"])
    with pytest.raises(httpx.HTTPStatusError):
        beta_images.build(["web-console"])
    with pytest.raises(ValueError, match="services"):
        beta_images.build(["echo-mcp"])
    monkeypatch.setenv("TAG", "agentxctl-v1.0.0")
    with pytest.raises(ValueError, match="beta"):
        beta_images.build(["web-console"])
    assert len(calls) == 1
