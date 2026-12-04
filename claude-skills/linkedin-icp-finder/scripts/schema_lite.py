#!/usr/bin/env python3
"""Minimal JSON Schema validator for the subset used in this repository.

Standard library only, so skills can run it without installing anything.

Supported keywords:
    type, properties, required, additionalProperties, items, enum, const,
    minItems, maxItems, uniqueItems, minLength, maxLength, pattern,
    minimum, maximum, format (date), anyOf, oneOf, $ref (local "#/$defs/..."),
    $defs.
Annotation keywords are ignored: $schema, $id, $comment, title,
description, examples, default, and any key starting with "x-".
Any other keyword raises SchemaError, so a schema never relies on a
check that silently does nothing.

Usage as a script:
    python3 schema_lite.py <schema.json> <instance.json> [--json]

Exit codes: 0 valid, 1 invalid instance, 2 unreadable input or bad schema.
"""

import datetime
import json
import re
import sys

ANNOTATIONS = {"$schema", "$id", "$comment", "title", "description", "examples", "default", "$defs"}
SUPPORTED = {
    "type", "properties", "required", "additionalProperties", "items", "enum", "const",
    "minItems", "maxItems", "uniqueItems", "minLength", "maxLength", "pattern",
    "minimum", "maximum", "format", "anyOf", "oneOf", "$ref",
}
FORMATS = {"date"}


class SchemaError(Exception):
    """The schema itself uses something this validator does not support."""


def _type_ok(value, name):
    if name == "object":
        return isinstance(value, dict)
    if name == "array":
        return isinstance(value, list)
    if name == "string":
        return isinstance(value, str)
    if name == "boolean":
        return isinstance(value, bool)
    if name == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    if name == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if name == "null":
        return value is None
    raise SchemaError("unknown type %r" % name)


def _resolve(ref, root):
    if not ref.startswith("#/"):
        raise SchemaError("only local $ref values are supported: %r" % ref)
    node = root
    for part in ref[2:].split("/"):
        if not isinstance(node, dict) or part not in node:
            raise SchemaError("cannot resolve $ref %r" % ref)
        node = node[part]
    return node


def _path(parts):
    out = "$"
    for part in parts:
        out += "[%d]" % part if isinstance(part, int) else ".%s" % part
    return out


def validate(instance, schema, root=None, path=()):
    """Return a list of (path, message) errors. An empty list means valid."""
    root = schema if root is None else root
    if schema is True:
        return []
    if schema is False:
        return [(_path(path), "no value is allowed here")]
    if not isinstance(schema, dict):
        raise SchemaError("schema must be an object or a boolean")
    for key in schema:
        if key not in SUPPORTED and key not in ANNOTATIONS and not key.startswith("x-"):
            raise SchemaError("unsupported keyword %r at %s" % (key, _path(path)))

    if "$ref" in schema:
        return validate(instance, _resolve(schema["$ref"], root), root, path)

    errors = []
    here = _path(path)

    if "type" in schema:
        names = schema["type"] if isinstance(schema["type"], list) else [schema["type"]]
        if not any(_type_ok(instance, n) for n in names):
            return [(here, "expected %s" % " or ".join(names))]

    if "const" in schema and instance != schema["const"]:
        errors.append((here, "must be %r" % (schema["const"],)))
    if "enum" in schema and instance not in schema["enum"]:
        errors.append((here, "must be one of %s" % ", ".join(repr(v) for v in schema["enum"])))

    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < schema["minLength"]:
            errors.append((here, "must have at least %d characters" % schema["minLength"]))
        if "maxLength" in schema and len(instance) > schema["maxLength"]:
            errors.append((here, "must have at most %d characters" % schema["maxLength"]))
        if "pattern" in schema and not re.search(schema["pattern"], instance):
            errors.append((here, "does not match pattern %s" % schema["pattern"]))
        if "format" in schema:
            fmt = schema["format"]
            if fmt not in FORMATS:
                raise SchemaError("unsupported format %r" % fmt)
            try:
                datetime.date.fromisoformat(instance)
                if not re.match(r"^\d{4}-\d{2}-\d{2}$", instance):
                    raise ValueError
            except ValueError:
                errors.append((here, "must be a date in YYYY-MM-DD format"))

    if isinstance(instance, (int, float)) and not isinstance(instance, bool):
        if "minimum" in schema and instance < schema["minimum"]:
            errors.append((here, "must be at least %s" % schema["minimum"]))
        if "maximum" in schema and instance > schema["maximum"]:
            errors.append((here, "must be at most %s" % schema["maximum"]))

    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < schema["minItems"]:
            errors.append((here, "must have at least %d items" % schema["minItems"]))
        if "maxItems" in schema and len(instance) > schema["maxItems"]:
            errors.append((here, "must have at most %d items" % schema["maxItems"]))
        if schema.get("uniqueItems"):
            seen = []
            for item in instance:
                if item in seen:
                    errors.append((here, "items must be unique"))
                    break
                seen.append(item)
        if "items" in schema:
            for index, item in enumerate(instance):
                errors += validate(item, schema["items"], root, path + (index,))

    if isinstance(instance, dict):
        for key in schema.get("required", []):
            if key not in instance:
                errors.append((here, "missing required property %r" % key))
        properties = schema.get("properties", {})
        for key, value in instance.items():
            if key in properties:
                errors += validate(value, properties[key], root, path + (key,))
            elif "additionalProperties" in schema:
                extra = schema["additionalProperties"]
                if extra is False:
                    errors.append((_path(path + (key,)), "unknown property"))
                elif extra is not True:
                    errors += validate(value, extra, root, path + (key,))

    if "anyOf" in schema:
        if not any(not validate(instance, option, root, path) for option in schema["anyOf"]):
            errors.append((here, "does not match any allowed shape"))
    if "oneOf" in schema:
        matches = sum(1 for option in schema["oneOf"] if not validate(instance, option, root, path))
        if matches != 1:
            errors.append((here, "must match exactly one allowed shape (matched %d)" % matches))

    return errors


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    if len(args) != 2:
        print(__doc__.strip().splitlines()[0], file=sys.stderr)
        print("usage: schema_lite.py <schema.json> <instance.json> [--json]", file=sys.stderr)
        return 2
    try:
        with open(args[0], encoding="utf-8") as handle:
            schema = json.load(handle)
        with open(args[1], encoding="utf-8") as handle:
            instance = json.load(handle)
        errors = validate(instance, schema)
    except (OSError, ValueError, SchemaError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 2
    if as_json:
        print(json.dumps({"valid": not errors, "errors": [{"path": p, "message": m} for p, m in errors]}, indent=2))
    elif errors:
        for p, m in errors:
            print("%s: %s" % (p, m))
    else:
        print("valid")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
