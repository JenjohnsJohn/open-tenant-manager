import re


def register(registry, key, slug):
    slug = slug.strip().lower()
    if not key or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("invalid slug")
    if key in registry and registry[key] != slug:
        raise ValueError("rename requires migration")
    if key not in registry and slug in registry.values():
        raise ValueError("taken")
    return {**registry, key:slug}
