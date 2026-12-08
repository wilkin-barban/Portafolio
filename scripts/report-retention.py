#!/usr/bin/env python3
"""Read-only inventory of Portafolio's own image history."""

import argparse
from datetime import datetime, timezone
import json
import re
import subprocess
import sys

CONTAINER = "portfolio-web"
REPO = "portafolio-portfolio"
IMAGE = re.compile(r"sha256:[0-9a-f]{64}")
FULL_ID = re.compile(r"[0-9a-f]{64}")
FMT = "\t".join((
    "{{.Name}}", "{{.Id}}", "{{.Image}}", "{{.State.Status}}",
    "{{if .State.Health}}{{.State.Health.Status}}{{end}}",
    '{{index .Config.Labels "com.docker.compose.project"}}',
    '{{index .Config.Labels "com.docker.compose.service"}}',
    '{{index .Config.Labels "com.docker.compose.config-hash"}}',
))


def docker(*args):
    return subprocess.run(["docker", *args], check=True, capture_output=True,
                          text=True, timeout=15).stdout.strip()


def active(run):
    row = run("container", "inspect", "--format", FMT, CONTAINER)
    name, cid, image, state, health, project, service, config = row.split("\t")
    if ((name, state, health, project, service) !=
            ("/portfolio-web", "running", "healthy", "portafolio", "portfolio")
            or not FULL_ID.fullmatch(cid) or not IMAGE.fullmatch(image)
            or not FULL_ID.fullmatch(config)):
        raise ValueError("No se pudo verificar la identidad y salud de portfolio-web")
    return {"container_id": cid, "image_id": image, "compose_config_hash": config}


def tags(run):
    refs = {}
    rows = run("image", "ls", "--no-trunc", "--filter", f"reference={REPO}:*",
               "--format", "{{.Repository}}\t{{.Tag}}\t{{.ID}}")
    for row in rows.splitlines():
        repo, tag, image = row.split("\t")
        if repo != REPO or tag == "<none>":
            continue
        if not IMAGE.fullmatch(image) or (tag in refs and refs[tag] != image):
            raise ValueError("Inventario de etiquetas ambiguo o inválido")
        refs[tag] = image
    return refs


def policy_tag(tag):
    if not re.fullmatch(r"retention-[0-9]{8}T[0-9]{6}Z", tag):
        return False
    try:
        datetime.strptime(tag.removeprefix("retention-"), "%Y%m%dT%H%M%SZ")
        return True
    except ValueError:
        return False


def collect(keep=3, run=docker):
    current, refs = active(run), tags(run)
    if current != active(run) or refs != tags(run):
        raise ValueError("Cambió el inventario durante la lectura; vuelve a ejecutar")
    policy = sorted((tag for tag in refs if policy_tag(tag)), reverse=True)
    protected = sorted(set(refs) - set(policy))
    manual = {refs[tag] for tag in protected}
    live = current["image_id"]
    seen, older, aliases = {live}, [], []
    for tag in policy:
        image = refs[tag]
        if image in seen:
            aliases.append(tag)
        else:
            seen.add(image)
            older.append({"tag": tag, "image_id": image, "has_non_policy_alias": image in manual})
    return {
        "mode": "report-only", "project": "portafolio", "image_repository": REPO,
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "current": {**current, "tags": sorted(t for t in refs if refs[t] == live)},
        "keep_previous": keep, "previous_observed_images": older[:keep],
        "older_images_for_review_only": older[keep:],
        "duplicate_or_active_policy_tags": aliases,
        "non_policy_tags_preserved": protected, "deletion_enabled": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--keep", type=int, default=3)
    args = parser.parse_args()
    if not 1 <= args.keep <= 50:
        parser.error("--keep debe estar entre 1 y 50")
    try:
        report = collect(args.keep)
    except (OSError, subprocess.SubprocessError):
        print("retención: falló una consulta Docker; no se publicó el informe", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"retención: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
