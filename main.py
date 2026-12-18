"""Wrapper for backward compatibility - imports from scripts.main"""
from scripts.main import (
    main,
    PARTY_TEMPLATES,
    PARTY_TEMPLATES_RANDOM,
    PARTY_TEMPLATES_BY_CLASS,
    _build_party,
    _build_party_by_subclasses,
    _load_party,
)
from scripts.cli import build_parser

if __name__ == "__main__":
    main()