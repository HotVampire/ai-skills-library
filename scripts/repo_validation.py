"""Strict YAML/JSON readers shared by repository tooling."""

from __future__ import annotations

import json
import re
from typing import Any

import yaml


class DuplicateKeyError(ValueError):
    """Raised when a YAML or JSON mapping repeats a key."""


class UniqueKeySafeLoader(yaml.SafeLoader):
    """PyYAML SafeLoader with YAML 1.2 boolean handling and unique keys."""


UniqueKeySafeLoader.yaml_implicit_resolvers = {
    key: list(value)
    for key, value in yaml.SafeLoader.yaml_implicit_resolvers.items()
}

# YAML 1.1 treats on/off/yes/no as booleans. GitHub Actions uses "on" as a key.
for first, resolvers in list(UniqueKeySafeLoader.yaml_implicit_resolvers.items()):
    UniqueKeySafeLoader.yaml_implicit_resolvers[first] = [
        (tag, pattern)
        for tag, pattern in resolvers
        if tag != "tag:yaml.org,2002:bool"
    ]

UniqueKeySafeLoader.add_implicit_resolver(
    "tag:yaml.org,2002:bool",
    re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"),
    list("tTfF"),
)


def _construct_unique_mapping(
    loader: UniqueKeySafeLoader, node: yaml.MappingNode, deep: bool = False
) -> dict[Any, Any]:
    loader.flatten_mapping(node)
    mapping: dict[Any, Any] = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            duplicate = key in mapping
        except TypeError as exc:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                "found an unhashable mapping key",
                key_node.start_mark,
            ) from exc
        if duplicate:
            raise yaml.constructor.ConstructorError(
                "while constructing a mapping",
                node.start_mark,
                f"duplicate key {key!r}",
                key_node.start_mark,
            )
        mapping[key] = loader.construct_object(value_node, deep=deep)
    return mapping


UniqueKeySafeLoader.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
    _construct_unique_mapping,
)


def load_yaml(text: str) -> Any:
    """Load YAML safely, treating GitHub event key on as a string and rejecting duplicate keys."""
    return yaml.load(text, Loader=UniqueKeySafeLoader)


def _unique_json_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise DuplicateKeyError(f"duplicate JSON key: {key!r}")
        result[key] = value
    return result


def load_json(text: str) -> Any:
    """Load JSON and reject duplicate object keys."""
    return json.loads(text, object_pairs_hook=_unique_json_object)
