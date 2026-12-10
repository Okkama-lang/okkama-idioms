"""Validate M0 metadata and references without network or dependencies."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROUTES = {
    "philosophy": {"principle"}, "programming-model": {"proposal"},
    "rules": {"rule"}, "idioms": {"idiom"}, "anti-patterns": {"anti-pattern"},
    "proposals": {"proposal"}, "corpus": {"example"}, "decisions": {"approval"},
}
KEYS = set("$schema title type additionalProperties required properties enum pattern minLength minItems uniqueItems items".split())


def shape(schema, item, at):
    unknown = set(schema) - KEYS
    if unknown:
        raise ValueError(f"{at}: unsupported schema keys {sorted(unknown)}")
    want = schema.get("type")
    types = {"object": dict, "array": list, "string": str}
    if want is not None and want not in types:
        raise ValueError(f"{at}: unsupported type {want}")
    if want is not None and not isinstance(item, types[want]):
        raise ValueError(f"{at}: expected {want}")
    if "enum" in schema and item not in schema["enum"]:
        raise ValueError(f"{at}: invalid value {item!r}")
    if isinstance(item, str):
        if len(item.strip()) < schema.get("minLength", 0):
            raise ValueError(f"{at}: empty value")
        if "pattern" in schema and not re.search(schema["pattern"], item):
            raise ValueError(f"{at}: does not match pattern")
    if isinstance(item, list):
        if len(item) < schema.get("minItems", 0):
            raise ValueError(f"{at}: too few entries")
        if schema.get("uniqueItems") and len({json.dumps(x, sort_keys=True) for x in item}) != len(item):
            raise ValueError(f"{at}: duplicate list entry")
        if "items" in schema:
            for i, value in enumerate(item):
                shape(schema["items"], value, f"{at}[{i}]")
    if isinstance(item, dict):
        props = schema.get("properties", {})
        required = set(schema.get("required", [])) - item.keys()
        extra = item.keys() - props.keys()
        if required or (schema.get("additionalProperties") is False and extra):
            raise ValueError(f"{at}: missing {sorted(required)}, unexpected {sorted(extra)}")
        for key in item.keys() & props.keys():
            shape(props[key], item[key], f"{at}.{key}")


def references(entries):
    for identifier, record in entries.items():
        for target in (*record["references"], *record.get("principles", []), *record.get("rules", [])):
            if target not in entries or target == identifier:
                raise ValueError(f"{identifier}: invalid reference {target}")
        for field, kind in (("principles", "principle"), ("rules", "rule")):
            for target in record.get(field, []):
                if entries[target]["kind"] != kind:
                    raise ValueError(f"{identifier}: {target} is not a {kind}")
        if record["kind"] == "approval":
            subject = entries.get(record["subject"])
            if not subject or subject["kind"] == "approval":
                raise ValueError(f"{identifier}: invalid decision subject")
            if subject.get("decision") == identifier:
                if subject["revision"] != record["subject_revision"] or subject["status"] != record["outcome"]:
                    raise ValueError(f"{identifier}: decision does not match subject revision and status")
            continue
        decisive = {"approved", "rejected", "deferred", "superseded"}
        status = record["status"]
        if status in decisive:
            decision = entries.get(record.get("decision"))
            if not decision or decision["kind"] != "approval" or (
                decision["subject"], decision["subject_revision"], decision["outcome"]
            ) != (identifier, record["revision"], status):
                raise ValueError(f"{identifier}: a matching author decision is required")
        elif "decision" in record:
            raise ValueError(f"{identifier}: draft cannot claim a decision")
        if status == "approved" and record["kind"] == "rule":
            if not all(entries[p]["status"] == "approved" for p in record["principles"]):
                raise ValueError(f"{identifier}: requires approved parent principles")
        if record.get("classification") == "canonical":
            raise ValueError(f"{identifier}: canonical corpus forbidden until the pinned 0.8 replay gate exists")


def read_record(path, schemas):
    record = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(record, dict) or not isinstance(record.get("kind"), str) or record["kind"] not in schemas:
        raise ValueError(f"{path}: unknown record kind")
    shape(schemas[record["kind"]], record, path.name)
    companion = path.with_name(path.name.removesuffix(".meta.json") + ".md")
    if not companion.is_file() or not companion.read_text(encoding="utf-8").strip():
        raise ValueError(f"{path}: missing Markdown companion")
    return record


def validate(root):
    schemas = {p.stem: json.loads(p.read_text()) for p in (root / "schemas").glob("*.json")}
    expected = set().union(*ROUTES.values())
    if set(schemas) != expected:
        raise ValueError("schemas: missing or unexpected record kinds")
    templates = list((root / "templates").glob("*.meta.json"))
    if {p.name.split(".")[0] for p in templates} != expected:
        raise ValueError("templates: missing or unexpected kinds")
    for path in sorted(templates):
        read_record(path, schemas)
    entries = {}
    for path in sorted(root.rglob("*.meta.json")):
        if path.relative_to(root).parts[0] == "templates":
            continue
        record = read_record(path, schemas)
        if record["kind"] not in ROUTES.get(path.relative_to(root).parts[0], set()):
            raise ValueError(f"{path}: misplaced record type")
        if record["id"] in entries:
            raise ValueError(f"{path}: duplicate ID {record['id']}")
        entries[record["id"]] = record
    references(entries)
    return len(templates), len(entries)


if __name__ == "__main__":
    try:
        templates, entries = validate(ROOT)
    except (ValueError, OSError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
    print(f"Validated {templates} templates and {entries} catalogue records; compiler replay not enabled in M0.")
