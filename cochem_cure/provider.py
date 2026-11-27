"""Pure-stdlib CoChem-CURE course provider (`cochem.course-provider/1`)."""

from __future__ import annotations

import copy
import importlib.resources as importlib_resources
import json
import re
from functools import lru_cache
from typing import Any

SCHEMA_VERSION: str = "cochem.course-provider/1"
DISTRIBUTION_NAME: str = "cochem-cure"
PACKAGE_VERSION: str = "5.0.0"
REPOSITORY: str = "ProfJJK-CoChem/CoChem-CURE"

ALLOWED_COURSE_IDS: tuple[str, ...] = (
    "CHEM311",
    "CHEM312",
    "CHEM490",
    "CHEM410",
    "CHEM411",
)

OPERATIONS: tuple[str, ...] = (
    "list_courses",
    "get_course_profile",
    "get_course_pathway",
    "get_course_milestones",
    "validate_course_id",
)

_NORMALIZE_RE = re.compile(r"[\s\-_/]+")


def _normalize_course_token(raw: str) -> str:
    return _NORMALIZE_RE.sub("", raw.strip().upper())


@lru_cache(maxsize=1)
def _load_profile_registry() -> tuple[dict[str, dict[str, Any]], dict[str, str]]:
    """Load all authoritative course profile JSON resources once into memory."""
    profiles_dir = importlib_resources.files("cochem_cure").joinpath("profiles")
    profiles: dict[str, dict[str, Any]] = {}
    alias_map: dict[str, str] = {}

    for canonical_id in ALLOWED_COURSE_IDS:
        profile_resource = profiles_dir.joinpath(f"{canonical_id}.json")
        raw_text = profile_resource.read_text(encoding="utf-8")
        data: dict[str, Any] = json.loads(raw_text)
        if data.get("course_id") != canonical_id:
            raise ValueError(
                f"Course profile mismatch for {canonical_id}: "
                f"found course_id={data.get('course_id')!r}"
            )
        profiles[canonical_id] = data

        candidate_aliases: list[str] = [canonical_id]
        display_code = data.get("display_code")
        if isinstance(display_code, str) and display_code.strip():
            candidate_aliases.append(display_code)
        raw_aliases = data.get("aliases", [])
        if isinstance(raw_aliases, list):
            for entry in raw_aliases:
                if isinstance(entry, str) and entry.strip():
                    candidate_aliases.append(entry)

        for alias in candidate_aliases:
            token = _normalize_course_token(alias)
            if token:
                alias_map[token] = canonical_id

    return profiles, alias_map


def _resolve_canonical_course_id(course_id: str) -> str | None:
    if not isinstance(course_id, str) or not course_id.strip():
        return None
    _, alias_map = _load_profile_registry()
    return alias_map.get(_normalize_course_token(course_id))


def get_allowed_course_ids() -> tuple[str, ...]:
    """Return the canonical ordered tuple of supported CoChem-CURE course IDs."""
    return ALLOWED_COURSE_IDS


def validate_course_id(course_id: str) -> str:
    """Validate and normalize a course identifier, returning its canonical ID.

    Raises:
        ValueError: If `course_id` is empty, non-string, or unrecognized.
    """
    canonical = _resolve_canonical_course_id(course_id)
    if canonical is None:
        allowed = ", ".join(ALLOWED_COURSE_IDS)
        raise ValueError(
            f"Unknown or unsupported CoChem-CURE course_id: {course_id!r}. "
            f"Allowed course IDs: {allowed}."
        )
    return canonical


def list_courses() -> list[dict[str, Any]]:
    """Return deep copies of all registered course profiles in canonical order."""
    profiles, _ = _load_profile_registry()
    return [copy.deepcopy(profiles[cid]) for cid in ALLOWED_COURSE_IDS]


def get_course_profile(course_id: str) -> dict[str, Any]:
    """Return a deep copy of the authoritative profile for `course_id`.

    Case-insensitive and alias-aware (e.g., ``CHEM312L`` / ``CHEM 312L`` ->
    ``CHEM312``, ``CHEM 311`` -> ``CHEM311``, ``CHEM 490`` -> ``CHEM490``).

    Raises:
        KeyError: If `course_id` does not resolve to a registered course.
    """
    canonical = _resolve_canonical_course_id(course_id)
    if canonical is None:
        raise KeyError(f"Unknown CoChem-CURE course_id: {course_id!r}")
    profiles, _ = _load_profile_registry()
    return copy.deepcopy(profiles[canonical])


def get_course_milestones(course_id: str) -> list[dict[str, Any]]:
    """Return the structured milestone list for `course_id`.

    Raises:
        KeyError: If `course_id` does not resolve to a registered course.
    """
    profile = get_course_profile(course_id)
    milestones = profile.get("milestones", [])
    return copy.deepcopy(list(milestones))


def get_course_pathway(course_id: str) -> dict[str, Any]:
    """Return the full pathway (profile, ordered modules/steps, and guide text).

    Raises:
        KeyError: If `course_id` does not resolve to a registered course.
        FileNotFoundError: If the bundled markdown guide resource is missing.
    """
    profile = get_course_profile(course_id)
    guide_filename = str(profile["guide_filename"])
    guide_resource = (
        importlib_resources.files("cochem_cure")
        .joinpath("guides")
        .joinpath(guide_filename)
    )
    if not guide_resource.is_file():
        raise FileNotFoundError(
            f"Bundled course guide {guide_filename!r} not found for "
            f"{profile['course_id']!r}."
        )
    guide_markdown = guide_resource.read_text(encoding="utf-8")
    modules = copy.deepcopy(list(profile.get("pathway_modules", [])))
    milestones = copy.deepcopy(list(profile.get("milestones", [])))
    return {
        "schema_version": SCHEMA_VERSION,
        "course_id": profile["course_id"],
        "display_code": profile["display_code"],
        "title": profile["title"],
        "profile": profile,
        "modules": modules,
        "steps": copy.deepcopy(modules),
        "milestones": milestones,
        "guide_filename": guide_filename,
        "guide_markdown": guide_markdown,
    }


def cure_provider() -> dict[str, Any]:
    """Entry-point provider descriptor for `cochem.course_providers`."""
    return {
        "schema": SCHEMA_VERSION,
        "schema_version": SCHEMA_VERSION,
        "distribution": DISTRIBUTION_NAME,
        "version": PACKAGE_VERSION,
        "repository": REPOSITORY,
        "operations": list(OPERATIONS),
        "allowed_course_ids": list(ALLOWED_COURSE_IDS),
        "courses": list_courses(),
    }
