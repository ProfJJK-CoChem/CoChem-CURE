"""CoChem-CURE canonical course profiles, milestones, and pathways registry."""

from __future__ import annotations

from cochem_cure.provider import (
    ALLOWED_COURSE_IDS,
    DISTRIBUTION_NAME,
    OPERATIONS,
    PACKAGE_VERSION,
    REPOSITORY,
    SCHEMA_VERSION,
    cure_provider,
    get_allowed_course_ids,
    get_course_milestones,
    get_course_pathway,
    get_course_profile,
    list_courses,
    validate_course_id,
)

__version__ = PACKAGE_VERSION

__all__ = [
    "ALLOWED_COURSE_IDS",
    "DISTRIBUTION_NAME",
    "OPERATIONS",
    "PACKAGE_VERSION",
    "REPOSITORY",
    "SCHEMA_VERSION",
    "__version__",
    "cure_provider",
    "get_allowed_course_ids",
    "get_course_milestones",
    "get_course_pathway",
    "get_course_profile",
    "list_courses",
    "validate_course_id",
]
