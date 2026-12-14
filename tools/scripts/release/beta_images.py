"""Build selected beta services with xtask and push only absent public tags."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import httpx
import yaml

VALUES = Path("deploy/values/dockerhub-beta.yaml")


def build(services: list[str]) -> None:
    images = yaml.safe_load(VALUES.read_text(encoding="utf-8"))["global"]["images"]
    tag = images["tag"]
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+-beta", tag) or os.environ["TAG"] != f"agentxctl-{tag}":
        raise ValueError("expected the matching development beta tag")
    if not services or not set(services) <= set(images["services"]):
        raise ValueError("only services in the beta deployment can be pushed")

    command = ["cargo", "xtask", "images", "--values", VALUES.as_posix(), "--skip-kubernetes-import", "--push"]
    for service in services:
        repository = f"{images['registry']}/{images['repositoryPrefix']}{service.removeprefix('agentx-')}"
        response = httpx.get(f"https://hub.docker.com/v2/repositories/{repository}/tags/{tag}", timeout=30)
        if response.status_code == 404:
            command.extend(("--service", service))
        else:
            response.raise_for_status()
            # prepare_candidate checks every digest and both source labels, including on retries.
            print(f"Keeping existing {repository}:{tag} for source verification")
    if "--service" in command:
        subprocess.run(command, check=True)


if __name__ == "__main__":
    build(sys.argv[1:])
