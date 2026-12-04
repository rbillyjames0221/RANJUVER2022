#!/usr/bin/env python3
"""Generate a repository-specific, non-executing static engineering reference.

Run from the repository root:
  python -m pip install 'tree-sitter>=0.25,<0.26' 'tree-sitter-cpp>=0.23,<0.24' 'tree-sitter-c>=0.23,<0.25'
  python docs/codebase/tools/build_reference.py

No compilation, SQL execution, DLL loading, LFS downloads or game execution.
Only tracked RanSource and RanClient files are read. Output is regenerated.
"""
from __future__ import annotations

import collections
import hashlib
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote
import xml.etree.ElementTree as ET

from tree_sitter import Language, Parser
import tree_sitter_cpp
import tree_sitter_c

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "docs" / "codebase" / "generated"
REPO = "https://github.com/rbillyjames0221/RANJUVER2022"
CODE = {".c", ".cpp", ".cxx", ".cc", ".h", ".hpp", ".hxx", ".inl", ".ipp"}
TEXT = {".txt", ".ini", ".cfg", ".conf", ".xml", ".sql", ".lst", ".json", ".csv", ".htm", ".html", ".md", ".bat", ".cmd", ".log"}
DANGEROUS = re.compile(r"(?i)(?:pass(?:word|wd|phrase)|secret|api[_ -]?key|access[_ -]?token|auth[_ -]?token|private[_ -]?key|credential|connection[_ -]?string)")
STRINGS = re.compile(r'''(?:"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')''')
DOUBLE_STRINGS = re.compile(r'"((?:\\.|[^"\\\n])*)"')
COMMENTS = re.compile(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|//[^\n]*|/\*[\s\S]*?\*/')
INCLUDE = re.compile(r'(?m)^\s*#\s*include\s*([<"])([^">]+)[">]')
MACRO = re.compile(r'^\s*#\s*(?:if|ifdef|ifndef|elif|else|endif|define|undef)\b')
LEXICAL = re.compile(r'(?<![A-Za-z0-9_])(?:if|else|for|while|switch|case|return|throw|sizeof)\b|(?:[+\-*/%&|^<>!=]=|\+\+|--|<<|>>|&&|\|\||(?<!\w)=(?!=)|[+*/%]|(?<!-)-(?!>))')
CALLISH = re.compile(r'\b([A-Za-z_][A-Za-z_0-9]*)\s*\(')
SAFE_ID = re.compile(r'^[A-Za-z_][A-Za-z0-9_.:\-\[\]]{0,159}$')
TICK = chr(96)
counter = collections.Counter()
definitions = collections.defaultdict(set)
references = collections.defaultdict(lambda: collections.defaultdict(set))
asset_links = collections.defaultdict(lambda: collections.defaultdict(set))
include_reverse = collections.defaultdict(list)
include_forward = collections.defaultdict(list)
project_members = collections.defaultdict(set)
parse_errors = []
unresolved_include = []
ambiguous_include = []
source_docs = {}
binary_text = []
text_groups = collections.defaultdict(list)
pointer_groups = collections.defaultdict(list)
pointer_summary = collections.defaultdict(lambda: [0, 0])
source_files = []
project_docs = []


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


SNAPSHOT = git("log", "-1", "--format=%H", "--", "RanSource", "RanClient").decode().strip()
HEAD = git("rev-parse", "HEAD").decode().strip()
TRACKED = [x.decode("utf-8", errors="surrogateescape") for x in git("ls-files", "-z", "--", "RanSource", "RanClient").split(b"\0") if x]
TRACKED_SET = set(TRACKED)
CASE_PATHS = collections.defaultdict(list)
BASENAMES = collections.defaultdict(list)
ASSET_NAMES = collections.defaultdict(list)
for path in TRACKED:
    CASE_PATHS[path.casefold()].append(path)
    BASENAMES[posixpath.basename(path).casefold()].append(path)
    if path.startswith("RanClient/"):
        ASSET_NAMES[posixpath.basename(path).casefold()].append(path)


def md(text):
    return str(text).replace("|", r"\|").replace("\r", "").replace("\n", " ")


def code(text):
    return TICK + md(text).replace(TICK, "'") + TICK


def relative(from_doc, target):
    return quote(posixpath.relpath(target, posixpath.dirname(from_doc)), safe="/.-_~#")


def source_link(path, start=None, end=None):
    link = REPO + "/blob/" + SNAPSHOT + "/" + quote(path, safe="/")
    if start is not None:
        link += "#L" + str(start)
        if end is not None and end != start:
            link += "-L" + str(end)
    return link


def loc(path, start, end=None):
    label = "L" + str(start) + (("–" + str(end)) if end is not None and end != start else "")
    return "[" + label + "](" + source_link(path, start, end) + ")"


def read_text(path, raw=None):
    raw = (ROOT / path).read_bytes() if raw is None else raw
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16", errors="replace"), "utf-16"
    for encoding in ("utf-8-sig", "cp949", "cp1252"):
        try:
            return raw.decode(encoding), encoding
        except UnicodeError:
            pass
    return raw.decode("utf-8", errors="replace"), "utf-8 replacement"


def is_text(raw):
    sample = raw[:8192]
    if sample.startswith((b"\xff\xfe", b"\xfe\xff")):
        return True
    if b"\0" in sample:
        return False
    return not sample or sum(c < 32 and c not in (9, 10, 12, 13) for c in sample) / len(sample) < .05


def redact(value):
    # Avoid reproducing strings, SQL parameters, credentials and config values.
    value = STRINGS.sub('"<string>"', value)
    if DANGEROUS.search(value):
        value = re.sub(r'\b(?:0[xX][0-9A-Fa-f]+|\d+(?:\.\d+)?)\b', "<number>", value)
    return " ".join(value.split())


def comment_free(text):
    return COMMENTS.sub(lambda m: m.group() if m.group().startswith(('"', "'")) else re.sub(r"[^\n]", " ", m.group()), text)


def page(path):
    return "source/" + path.removeprefix("RanSource/") + ".md"


def write(doc, text):
    destination = OUT / doc
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text.rstrip() + "\n", encoding="utf-8")
    counter["markdown_pages"] += 1


def write_parts(doc, title, preamble, sections, max_chars=180000):
    """Keep large references navigable without dropping any section or line."""
    body = preamble + "\n\n" + "\n\n".join(sections)
    if len(body) <= max_chars:
        write(doc, "# " + title + "\n\n" + body)
        return
    chunks = []
    current = []
    length = 0
    for section in sections:
        lines = section.splitlines(keepends=True)
        for line in lines:
            if current and length + len(line) > max_chars:
                chunks.append("".join(current))
                current, length = [], 0
            current.append(line + ("\n" if not line.endswith("\n") else ""))
            length += len(line) + 1
        current.append("\n\n")
        length += 2
    if current:
        chunks.append("".join(current))
    links = []
    for i, chunk in enumerate(chunks, 1):
        part = doc.removesuffix(".md") + ".part-" + str(i).zfill(3) + ".md"
        links.append("- [Part " + str(i) + "](" + relative(doc, part) + ")")
        write(part, "# " + title + " — part " + str(i) + "\n\n[Back to file index](" + relative(part, doc) + ")\n\n" + chunk)
    write(doc, "# " + title + "\n\n" + preamble + "\n\n## Complete reference in parts\n\n" + "\n".join(links))


def pointer(raw):
    match = re.fullmatch(rb"version https://git-lfs.github.com/spec/v1\r?\noid sha256:([0-9a-f]{64})\r?\nsize (\d+)\r?\n?", raw)
    return (match.group(1).decode(), int(match.group(2))) if match else None


def candidate_assets(value):
    # C++ escaped backslashes and Windows path case; no dynamic name evaluation.
    value = value.replace("\\\\", "\\").replace("\\", "/").strip()
    value = value.strip("/")
    base = posixpath.basename(value).casefold()
    choices = ASSET_NAMES.get(base, [])
    if "/" in value:
        tail = "/" + value.casefold().lstrip("./")
        narrowed = [p for p in choices if p.casefold().endswith(tail)]
        if narrowed:
            choices = narrowed
    return choices


def register_assets(text, path):
    for match in DOUBLE_STRINGS.finditer(comment_free(text)):
        assets = candidate_assets(match.group(1))
        if assets:
            line = text.count("\n", 0, match.start()) + 1
            for asset in assets:
                asset_links[asset][path].add(line)


def resolve_include(path, name):
    name = name.replace("\\", "/")
    direct = posixpath.normpath(posixpath.join(posixpath.dirname(path), name))
    if direct in TRACKED_SET:
        return "relative-exact", [direct]
    local = CASE_PATHS.get(direct.casefold(), [])
    if local:
        return "relative-casefold", local
    if name in TRACKED_SET:
        return "root-exact", [name]
    choices = BASENAMES.get(posixpath.basename(name).casefold(), [])
    if "/" in name:
        suffix = "/" + name.casefold().lstrip("./")
        narrowed = [x for x in choices if x.casefold().endswith(suffix)]
        if narrowed:
            choices = narrowed
    return ("basename-candidate" if choices else "external/unresolved"), choices


def include_records(path, text):
    rows = []
    for m in INCLUDE.finditer(comment_free(text)):
        line = text.count("\n", 0, m.start()) + 1
        kind, candidates = resolve_include(path, m.group(2))
        counter["include_directives"] += 1
        if not candidates:
            unresolved_include.append((path, line, m.group(2)))
        elif len(candidates) > 1:
            ambiguous_include.append((path, line, m.group(2), candidates))
        for candidate in candidates:
            include_reverse[candidate].append((path, line, kind))
            include_forward[path].append((candidate, line, kind))
        rows.append((line, m.group(2), kind, candidates))
    return rows


def xml_name(tag):
    return tag.rsplit("}", 1)[-1]


def project_reference(path, value):
    local = posixpath.normpath(posixpath.join(posixpath.dirname(path), value.replace("\\", "/")))
    if local in TRACKED_SET:
        return local
    choices = CASE_PATHS.get(local.casefold(), [])
    return choices[0] if len(choices) == 1 else None


def inspect_project(path, text):
    doc = "build/" + path.removeprefix("RanSource/") + ".md"
    out = ["Source: [" + md(path) + "](" + source_link(path) + ")"]
    try:
        root = ET.fromstring(text)
        flags = {"ConfigurationType", "PlatformToolset", "WindowsTargetPlatformVersion", "CharacterSet", "UseOfMfc", "OutDir", "IntDir", "TargetName", "TargetExt", "AdditionalIncludeDirectories", "AdditionalLibraryDirectories", "AdditionalDependencies", "PreprocessorDefinitions", "RuntimeLibrary", "LanguageStandard", "SubSystem", "PrecompiledHeader", "PrecompiledHeaderFile", "AdditionalOptions", "CompileAs", "Optimization", "TreatWarningAsError", "WholeProgramOptimization", "LinkTimeCodeGeneration"}
        out.append("\n## Build settings by configuration\n")
        for group in root:
            rows = []
            for node in group.iter():
                name = xml_name(node.tag)
                if name in flags and node.text:
                    val = redact(node.text)
                    if DANGEROUS.search(val):
                        val = "<redacted setting>"
                    rows.append("- " + code(name) + ": " + code(val))
            if rows:
                condition = group.attrib.get("Condition", "(all)")
                out.append("### " + md(xml_name(group.tag)) + " " + code(redact(condition)) + "\n" + "\n".join(rows))
        out.append("\n## Project membership and references\n")
        for node in root.iter():
            name = xml_name(node.tag)
            inc = node.attrib.get("Include")
            if inc and name in {"ProjectConfiguration", "ClCompile", "ClInclude", "ResourceCompile", "None", "Image", "CustomBuild", "ProjectReference"}:
                resolved = project_reference(path, inc)
                if resolved:
                    project_members[resolved].add(path)
                line = "- " + code(name) + " " + code(inc)
                if resolved:
                    line += " → [" + md(resolved) + "](" + source_link(resolved) + ")"
                elif name != "ProjectConfiguration":
                    line += " — unresolved/generated/external"
                out.append(line)
        counter["projects_parsed"] += 1
    except ET.ParseError as exc:
        out.append("XML parse error: " + md(exc))
        counter["projects_parse_error"] += 1
    write(doc, "# " + md(path) + "\n\n" + "\n\n".join(out))
    project_docs.append((path, doc))


def inspect_solution(path, text):
    out = ["Source: [" + md(path) + "](" + source_link(path) + ")", "\n## Solution projects and folders\n"]
    names = {}
    pattern = re.compile(r'^Project\("([^"]+)"\)\s*=\s*"([^"]+)",\s*"([^"]+)",\s*"([^"]+)"', re.M)
    for m in pattern.finditer(text):
        names[m.group(4).upper()] = m.group(2)
        target = project_reference(path, m.group(3))
        out.append("- " + code(m.group(2)) + " — " + code(m.group(3)) + (" → [" + md(target) + "](" + source_link(target) + ")" if target else " (solution folder or unresolved)"))
    out.append("\n## Explicit solution dependency sections\n")
    current = None
    in_deps = False
    for line in text.splitlines():
        m = pattern.match(line)
        if m:
            current = m.group(2)
        if "ProjectSection(ProjectDependencies)" in line:
            in_deps = True
        elif "EndProjectSection" in line:
            in_deps = False
        elif in_deps and "=" in line:
            identifier = line.split("=")[0].strip().upper()
            out.append("- " + code(current) + " → " + code(names.get(identifier, identifier)))
    out.append("\n## Solution configurations and project mappings\n")
    for line in text.splitlines():
        if "ActiveCfg" in line or ".Build.0" in line or re.match(r"\s*[^=]+\|[^=]+\s*=", line):
            out.append("- " + code(redact(line)))
    doc = "build/solution.md"
    write(doc, "# Visual Studio solution\n\n" + "\n".join(out))
    project_docs.append((path, doc))
    counter["solutions"] += 1


CPP = Parser(Language(tree_sitter_cpp.language()))
C = Parser(Language(tree_sitter_c.language()))


def walk(node):
    stack = [node]
    while stack:
        n = stack.pop()
        yield n
        stack.extend(reversed(n.named_children))


def node_text(node, raw):
    if node is None:
        return ""
    return raw[node.start_byte:node.end_byte].decode("utf-8", errors="replace")


def start(n):
    return n.start_point.row + 1


def end(n):
    return n.end_point.row + 1


def last_name(s):
    # Keep candidates rather than pretending to perform overload resolution.
    s = re.sub(r'<[^<>]*>', '', s)
    matches = re.findall(r'(?:~?[A-Za-z_][A-Za-z_0-9]*|operator\s*[^\s(]+)', s)
    return matches[-1] if matches else ""


def decl_name(node, raw):
    if node is None:
        return ""
    t = node.type
    if t in {"identifier", "field_identifier", "type_identifier", "qualified_identifier", "operator_name", "destructor_name", "template_function", "template_method", "template_type"}:
        return node_text(node, raw)
    nested = node.child_by_field_name("declarator")
    if nested is not None:
        return decl_name(nested, raw)
    for child in node.named_children:
        if child.type not in {"parameter_list", "type_qualifier", "attribute_specifier", "attribute_declaration", "type_identifier"}:
            got = decl_name(child, raw)
            if got:
                return got
    return ""


def function_name(n, raw):
    d = n.child_by_field_name("declarator")
    label = decl_name(d, raw)
    if not label:
        label = node_text(d, raw).split("(")[0]
    return redact(label) or "(unresolved declarator)"


def symbol_key(name):
    return name.strip()


def shard(name):
    return hashlib.sha1(name.encode("utf-8")).hexdigest()[:2]


def symbol_doc(name):
    return "symbols/" + shard(name) + ".md"


def symbol_anchor(name):
    return "sym-" + hashlib.sha1(name.encode("utf-8")).hexdigest()


def symbol_link(from_doc, name):
    return "[" + code(name) + "](" + relative(from_doc, symbol_doc(name)) + "#" + symbol_anchor(name) + ")"


def add_definition(name, path, line, kind):
    name = symbol_key(name)
    if not name:
        return
    definitions[name].add((path, line, kind))
    counter["definition_occurrences"] += 1


def add_reference(name, path, line, kind):
    if name:
        references[name][(path, kind)].add(line)


def line_statement(n, raw):
    return redact(node_text(n, raw))


OP_NODES = {
    "assignment_expression", "init_declarator", "binary_expression", "unary_expression",
    "update_expression", "conditional_expression", "return_statement", "throw_statement",
    "new_expression", "delete_expression", "cast_expression", "sizeof_expression",
    "call_expression", "break_statement", "continue_statement", "goto_statement",
}
CONTROL_NODES = {"if_statement", "switch_statement", "for_statement", "for_range_loop", "while_statement", "do_statement", "case_statement", "try_statement", "catch_clause"}
TYPE_NODES = {"class_specifier", "struct_specifier", "union_specifier", "enum_specifier"}
DECL_NODES = {"field_declaration", "type_definition", "alias_declaration", "enumerator", "declaration", "preproc_def", "preproc_function_def"}


def control_text(n, raw):
    if n.type in {"try_statement"}:
        return "try"
    body = n.child_by_field_name("body") or n.child_by_field_name("consequence")
    if n.type == "case_statement":
        v = n.child_by_field_name("value")
        return "case " + line_statement(v, raw) if v is not None else "default"
    if body is not None and body.start_byte > n.start_byte:
        return redact(raw[n.start_byte:body.start_byte].decode("utf-8", errors="replace"))
    if n.type == "do_statement":
        condition = n.child_by_field_name("condition")
        return "do ... while " + line_statement(condition, raw) if condition is not None else "do"
    condition = n.child_by_field_name("condition")
    return n.type + (" " + line_statement(condition, raw) if condition is not None else "")


def inspect_source(path, text, encoding):
    doc = page(path)
    source_docs[path] = doc
    source_files.append(path)
    raw = text.encode("utf-8")
    parser = C if path.lower().endswith(".c") else CPP
    tree = parser.parse(raw)
    root = tree.root_node
    counter["source_files_parsed"] += 1
    counter["source_lines"] += len(text.splitlines())
    records = []
    functions = []
    include_rows = include_records(path, text)
    register_assets(text, path)
    error_positions = []
    covered = set()
    calls = collections.defaultdict(set)
    declaration_rows = []
    global_rows = []
    function_rows = collections.defaultdict(list)
    preproc = []
    # Assign nested nodes to the innermost function definition, including inline methods.
    stack = [(root, None)]
    while stack:
        n, owner = stack.pop()
        typ = n.type
        line = start(n)
        if typ == "ERROR" or n.is_missing:
            error_positions.append((line, end(n), typ))
        if typ == "function_definition":
            owner = len(functions)
            name = function_name(n, raw)
            body = n.child_by_field_name("body")
            signature = redact(raw[n.start_byte:body.start_byte].decode("utf-8", errors="replace")) if body is not None else name
            functions.append((name, line, end(n), signature))
            key = last_name(name)
            add_definition(key, path, line, "function definition")
            counter["functions"] += 1
        if typ in TYPE_NODES:
            nn = n.child_by_field_name("name")
            if nn is not None:
                name = node_text(nn, raw)
                declaration_rows.append((line, end(n), typ, name))
                add_definition(last_name(name), path, line, typ)
        elif typ == "enumerator":
            name = node_text(n.child_by_field_name("name"), raw)
            add_definition(name, path, line, "enumerator")
        elif typ in {"preproc_def", "preproc_function_def"}:
            name = node_text(n.child_by_field_name("name"), raw)
            add_definition(name, path, line, typ)
        if typ in DECL_NODES and (owner is None or typ in {"field_declaration", "enumerator"}):
            # Do not copy entire class/enum/function bodies as a declaration.
            if not any(ch.type in TYPE_NODES or ch.type == "function_definition" for ch in n.named_children):
                declaration_rows.append((line, end(n), typ, line_statement(n, raw)))
            if typ in {"declaration", "field_declaration", "type_definition", "alias_declaration"}:
                d = n.child_by_field_name("declarator") or n.child_by_field_name("name")
                name = last_name(decl_name(d, raw))
                if name:
                    add_definition(name, path, line, typ)
        if typ == "call_expression":
            callee = node_text(n.child_by_field_name("function"), raw)
            key = last_name(callee)
            if key:
                calls[key].add(line)
                add_reference(key, path, line, "call candidate")
                counter["call_sites"] += 1
        elif typ in {"qualified_identifier", "type_identifier", "field_identifier"}:
            key = last_name(node_text(n, raw))
            if key:
                add_reference(key, path, line, typ)
        if typ in OP_NODES or typ in CONTROL_NODES:
            value = control_text(n, raw) if typ in CONTROL_NODES else line_statement(n, raw)
            if value:
                target = global_rows if owner is None else function_rows[owner]
                target.append((line, end(n) if typ in OP_NODES else line, typ, value))
                if typ in OP_NODES:
                    covered.update(range(line, end(n) + 1))
                else:
                    covered.add(line)
                counter["operation_nodes"] += 1
        stack.extend((child, owner) for child in reversed(n.named_children))

    # Preserve directives and a fallback for expressions outside parser coverage.
    # This also indexes legacy MFC macros and inactive preprocessor branches.
    for lineno, line in enumerate(comment_free(text).splitlines(), 1):
        if MACRO.match(line):
            preproc.append((lineno, redact(line)))
        elif lineno not in covered and LEXICAL.search(STRINGS.sub("", line)):
            records.append((lineno, redact(line)))
            counter["lexical_fallback_lines"] += 1
    if root.has_error:
        counter["source_files_with_parse_errors"] += 1
        parse_errors.append((path, error_positions))

    preamble = (
        "Source: [" + md(path) + "](" + source_link(path) + ")\n\n"
        + "- Encoding: " + code(encoding) + "; lines: " + str(len(text.splitlines())) + "\n"
        + "- Parsed function definitions: " + str(len(functions)) + "; syntax errors: " + str(len(error_positions)) + "\n"
        + "- Project membership: " + (", ".join("[" + md(p) + "](" + source_link(p) + ")" for p in sorted(project_members[path])) or "not explicitly resolved from project XML") + "\n"
        + "- Purpose evidence: implementation signatures, declarations, control flow, exact static expressions and calls below; the [directory inventory](" + relative(doc, "../DIRECTORY_INDEX.md") + ") supplies subsystem context.\n\n"
        + "Generated static syntax evidence. Expressions retain casts, operators and numeric literals, with string/sensitive values redacted. A call/name link is a candidate, not an executed or compiler-resolved edge. Preprocessor alternatives may be inactive."
    )
    sections = []
    if include_rows:
        section = ["## Includes"]
        for line, name, kind, candidates in include_rows:
            section.append("- " + loc(path, line) + " " + code(name) + " — " + kind + (": " + ", ".join("[" + md(p) + "](" + source_link(p) + ")" for p in candidates) if candidates else ""))
        sections.append("\n".join(section))
    if declaration_rows:
        section = ["## Types, fields, declarations, enumerators and macros"]
        for line, last, kind, value in sorted(set(declaration_rows)):
            section.append("- " + loc(path, line, last) + " **" + kind + "** " + code(value))
        sections.append("\n".join(section))
    if preproc:
        sections.append("## Conditional compilation and directives\n" + "\n".join("- " + loc(path, ln) + " " + code(val) for ln, val in preproc))
    if functions:
        sections.append("## Function list\n" + "\n".join("- " + loc(path, a, b) + " " + code(sig) + (" → " + symbol_link(doc, last_name(name)) if last_name(name) else "") for name, a, b, sig in functions))
        for i, (name, a, b, sig) in enumerate(functions):
            row = ["### " + md(name) + " — " + loc(path, a, b), "", code(sig), "", "Ordered static implementation evidence (operations, calls, conditions and returns):"]
            vals = sorted(set(function_rows[i]), key=lambda item: (item[0], item[1], item[2], item[3]))
            if not vals:
                row.append("- No extracted operation nodes; read linked source for macro/empty/declaration-only implementation.")
            else:
                for ln, last, kind, val in vals:
                    row.append("- " + loc(path, ln, last) + " **" + kind + "** " + code(val))
            sections.append("\n".join(row))
    if global_rows:
        sections.append("## Global, member initializer and inline expression evidence\n" + "\n".join("- " + loc(path, a, b) + " **" + kind + "** " + code(val) for a, b, kind, val in sorted(set(global_rows))))
    if calls:
        sections.append("## Call-name cross-reference candidates\n" + "\n".join("- " + symbol_link(doc, name) + ": " + ", ".join(loc(path, ln) for ln in sorted(lines)) for name, lines in sorted(calls.items())))
    if records:
        sections.append("## Lexical fallback (review macro or parser coverage)\n" + "\n".join("- " + loc(path, ln) + " " + code(value) for ln, value in records))
    if error_positions:
        sections.append("## Parser issue locations\n" + "\n".join("- " + loc(path, a, b) + " " + kind for a, b, kind in error_positions))
    if not sections:
        sections.append("No recognized syntax records; consult the original source file.")
    write_parts(doc, md(path), preamble, sections)


def inspect_client_text(path, raw):
    if not is_text(raw):
        binary_text.append(path)
        return
    text, encoding = read_text(path, raw)
    counter["client_text_files"] += 1
    group = posixpath.dirname(path)
    entry = ["### [" + md(posixpath.basename(path)) + "](" + source_link(path) + ")", "- Encoding: " + code(encoding) + "; " + str(len(text.splitlines())) + " lines."]
    ext = Path(path).suffix.lower()
    if ext == ".xml":
        try:
            root = ET.fromstring(text)
            tags = collections.Counter(xml_name(n.tag) for n in root.iter())
            attributes = collections.Counter(k for n in root.iter() for k in n.attrib)
            ids = set()
            for node in root.iter():
                for key, value in node.attrib.items():
                    if key.casefold() in {"id", "name", "key", "controlid", "control_id", "controlname"} and SAFE_ID.fullmatch(value) and not DANGEROUS.search(value):
                        ids.add(value)
                    for asset in candidate_assets(value):
                        asset_links[asset][path].add(0)
            entry.append("- XML tags: " + ", ".join(code(k) + " × " + str(v) for k, v in sorted(tags.items())))
            entry.append("- Attribute names: " + ", ".join(code(k) + " × " + str(v) for k, v in sorted(attributes.items())))
            entry.append("- Structural identifiers: " + (", ".join(code(x) for x in sorted(ids)) or "none recognized"))
            counter["client_xml_parsed"] += 1
        except ET.ParseError:
            entry.append("- XML could not be parsed; check encoding/legacy syntax.")
            counter["client_xml_parse_errors"] += 1
    elif ext == ".sql":
        # Schema object declarations only. Do not copy SQL bodies, parameters or data.
        objs = re.findall(r'(?im)^\s*(?:CREATE|ALTER)\s+(TABLE|PROCEDURE|PROC|VIEW|FUNCTION|TRIGGER|INDEX|DATABASE)\s+((?:\[[^\]\r\n]+\]|[A-Za-z_][\w.]*)+(?:\.(?:\[[^\]\r\n]+\]|[A-Za-z_][\w]*))?)', text)
        entry.append("- Declared schema objects: " + (", ".join(code(kind + " " + name) for kind, name in sorted(set(objs))) or "none recognized"))
    else:
        sections = set(re.findall(r'(?m)^\s*\[([A-Za-z0-9_. -]{1,100})\]\s*$', text))
        keys = set(re.findall(r'(?m)^\s*([A-Za-z_][A-Za-z0-9_.-]{0,100})\s*[:=]', text))
        entry.append("- Section names: " + (", ".join(code(x) for x in sorted(sections)) or "none recognized"))
        entry.append("- Key names (values omitted): " + (", ".join(code(x) for x in sorted(keys)) or "none recognized"))
    # Asset string matches only; no arbitrary text or config values in documentation.
    register_assets(text, path)
    text_groups[group].append("\n".join(entry))


def scan():
    # Parse build metadata first so the per-file pages can show membership.
    for path in TRACKED:
        ext = Path(path).suffix.lower()
        if path.startswith("RanSource/") and ext in {".vcxproj", ".sln"}:
            raw = (ROOT / path).read_bytes()
            if pointer(raw):
                counter["unhydrated_build_files"] += 1
                continue
            text, _ = read_text(path, raw)
            if ext == ".vcxproj":
                inspect_project(path, text)
            else:
                inspect_solution(path, text)
    for path in TRACKED:
        p = ROOT / path
        size = p.stat().st_size
        counter["tracked_files"] += 1
        counter["tracked_source" if path.startswith("RanSource/") else "tracked_client"] += 1
        ext = p.suffix.lower()
        info = pointer(p.read_bytes()) if size <= 300 else None
        if info:
            oid, length = info
            counter["lfs_pointers"] += 1
            counter["lfs_original_bytes"] += length
            directory = posixpath.dirname(path)
            pointer_groups[directory].append((path, oid, length))
            pointer_summary[directory][0] += 1
            pointer_summary[directory][1] += length
            if path.startswith("RanSource/") and ext in CODE:
                counter["source_code_unhydrated"] += 1
            continue
        if path.startswith("RanSource/") and ext in CODE:
            raw = p.read_bytes()
            if is_text(raw):
                text, encoding = read_text(path, raw)
                inspect_source(path, text, encoding)
            else:
                counter["source_code_binary"] += 1
                binary_text.append(path)
        elif path.startswith("RanClient/") and ext in TEXT:
            inspect_client_text(path, p.read_bytes())
        elif path.startswith("RanSource/") and ext in {".rc", ".rc2", ".def", ".ui", ".filters", ".user"}:
            # Structural metadata only; do not republish machine-local user config.
            raw = p.read_bytes()
            if is_text(raw):
                text, encoding = read_text(path, raw)
                register_assets(text, path)
                rows = include_records(path, text)
                doc = "source/" + path.removeprefix("RanSource/") + ".md"
                symbols = sorted(set(re.findall(r'\b(?:IDD_|IDC_|IDI_|IDR_|IDM_|IDS_)[A-Za-z0-9_]+\b', text)))
                write(doc, "# " + md(path) + "\n\nSource: [" + md(path) + "](" + source_link(path) + ")\n\n- Text resource / build metadata; " + str(len(text.splitlines())) + " lines.\n- Windows resource identifiers: " + (", ".join(code(s) for s in symbols) or "none recognized") + "\n\n## Includes\n" + "\n".join("- " + loc(path, a) + " " + code(b) + " — " + c + (": " + ", ".join(md(x) for x in d) if d else "") for a,b,c,d in rows))
                source_docs[path] = doc
                counter["source_resource_metadata_files"] += 1


def write_symbols():
    buckets = collections.defaultdict(list)
    all_names = set(definitions) | set(references)
    for name in sorted(all_names):
        buckets[shard(name)].append(name)
    for key, names in sorted(buckets.items()):
        doc = "symbols/" + key + ".md"
        sections = []
        for name in names:
            rows = ['<a id="' + symbol_anchor(name) + '"></a>', "## " + md(name)]
            defs = sorted(definitions.get(name, []))
            if defs:
                rows.append("### Definition/declaration candidates")
                rows.extend("- [" + md(path) + ":" + str(line) + "](" + source_link(path, line) + ") — " + kind for path,line,kind in defs)
            else:
                rows.append("No definition candidate in indexed source; may be SDK, macro, generated, member or unresolved.")
            if references.get(name):
                rows.append("### Reference candidates")
                for (path, kind), lines in sorted(references[name].items()):
                    rows.append("- [" + md(path) + "](" + source_link(path) + ") — " + kind + ": " + ", ".join(loc(path, ln) for ln in sorted(lines)))
            sections.append("\n".join(rows))
        # Shards must retain the explicit anchors used by per-source pages.
        # Git stores the full file even if the web UI truncates a large shard.
        write(doc, "# Symbol candidate shard " + key + "\n\nStatic unqualified names; same-name definitions are not resolved overloads. All recorded source line references follow.\n\n" + "\n\n".join(sections))
    counter["symbol_names"] = len(all_names)
    counter["unresolved_symbol_names"] = len(set(references) - set(definitions))
    write("SYMBOL_INDEX.md", "# Symbol index\n\nName-based definition and reference candidates (not compiler binding). Shards are SHA-1 prefixes of the unqualified symbol name. Every extracted name has a shard entry.\n\n" + "\n".join("- [" + k + "](" + "symbols/" + k + ".md) — " + str(len(v)) + " names" for k,v in sorted(buckets.items())))


def write_includes():
    by_module = collections.Counter()
    sections = []
    for target, rows in sorted(include_reverse.items()):
        sections.append("## [" + md(target) + "](" + source_link(target) + ")\n" + "\n".join("- [" + md(p) + ":" + str(ln) + "](" + source_link(p, ln) + ") — " + kind for p,ln,kind in sorted(set(rows))))
        target_module = "/".join(target.split("/")[:2])
        for p, _, kind in rows:
            source_module = "/".join(p.split("/")[:2])
            if source_module != target_module:
                by_module[(source_module, target_module, kind)] += 1
    write_parts("INCLUDE_REVERSE.md", "Reverse include reference", "All matched candidate includes; exact relative vs case-fold and basename candidates are distinguished.", sections)
    write("MODULE_EDGES.md", "# Cross-module include edges\n\nCounts of include candidate edges, not link-time dependency proof.\n\n| Source | Target | Resolution | Occurrences |\n|---|---|---|---:|\n" + "\n".join("| " + md(a) + " | " + md(b) + " | " + c + " | " + str(n) + " |" for (a,b,c),n in sorted(by_module.items())))
    write_parts("INCLUDE_UNRESOLVED.md", "Unresolved and ambiguous includes", "System headers, macros and project include-search paths are not compiler-resolved.", [
        "## Unresolved\n" + "\n".join("- [" + md(p) + ":" + str(ln) + "](" + source_link(p,ln) + ") " + code(n) for p,ln,n in unresolved_include),
        "## Multiple candidates\n" + "\n".join("- [" + md(p) + ":" + str(ln) + "](" + source_link(p,ln) + ") " + code(n) + ": " + ", ".join(md(x) for x in choices) for p,ln,n,choices in ambiguous_include)
    ])


def write_assets():
    sections = []
    for asset, srcs in sorted(asset_links.items()):
        sections.append("## [" + md(asset) + "](" + source_link(asset) + ")\n" + "\n".join("- [" + md(p) + "](" + source_link(p) + "): " + ", ".join(loc(p, ln) if ln else "XML attribute" for ln in sorted(lines)) for p,lines in sorted(srcs.items())))
    counter["assets_with_literal_candidates"] = len(asset_links)
    write_parts("ASSET_REFERENCES.md", "Named asset reverse references", "Literal, case-insensitive filename/suffix matches from source and available text data. Ambiguous basenames may have multiple candidates. Dynamic names and opaque asset-to-asset references are not resolved; lack of a match does not mean unused.", sections)
    dirs = []
    for group, rows in sorted(pointer_groups.items()):
        ident = hashlib.sha1(group.encode()).hexdigest()[:12]
        file = "lfs/" + ident + ".md"
        count, size = pointer_summary[group]
        dirs.append("- [" + md(group) + "](" + file + ") — " + str(count) + " pointers, " + str(size) + " original bytes")
        parts = []
        for i in range(0,len(rows),500):
            parts.append("## Entries " + str(i+1) + "–" + str(min(i+500,len(rows))) + "\n\n| File | Original bytes | SHA-256 |\n|---|---:|---|\n" + "\n".join("| [" + md(posixpath.basename(p)) + "](" + source_link(p) + ") | " + str(n) + " | " + h + " |" for p,h,n in rows[i:i+500]))
        write_parts(file, md(group), "Every LFS pointer in this directory; object bytes were not downloaded or decoded.", parts)
    write("LFS_INDEX.md", "# Git LFS object manifest\n\n" + str(counter["lfs_pointers"]) + " pointers; " + str(counter["lfs_original_bytes"]) + " declared original bytes (sum, not deduplicated storage). No LFS download or billing-triggering hydration performed.\n\n" + "\n".join(dirs))
    docs = []
    for group, entries in sorted(text_groups.items()):
        ident = hashlib.sha1(group.encode()).hexdigest()[:12]
        file = "client-text/" + ident + ".md"
        docs.append("- [" + md(group) + "](" + file + ") — " + str(len(entries)) + " text files")
        write_parts(file, md(group), "Available non-LFS text files; structural identifiers only. Config/SQL/data values and arbitrary text are intentionally omitted.", entries)
    write("CLIENT_TEXT.md", "# Client text structure\n\nAll recognized non-LFS text files grouped by directory. Binary and unhydrated files are recorded in the inventory and LFS index.\n\n" + "\n".join(docs))


def write_indexes():
    modules = collections.defaultdict(list)
    for path, doc in sorted(source_docs.items()):
        modules[posixpath.dirname(path)].append((path, doc))
    index = []
    for module, entries in sorted(modules.items()):
        file = "source/" + module.removeprefix("RanSource/") + "/INDEX.md" if module != "RanSource" else "source/INDEX.md"
        index.append("- [" + md(module) + "](" + file + ") — " + str(len(entries)) + " indexed files")
        write(file, "# " + md(module) + "\n\n" + "\n".join("- [" + md(posixpath.basename(p)) + "](" + relative(file,d) + ") · [original](" + source_link(p) + ")" for p,d in entries))
    write("SOURCE_INDEX.md", "# Per-file implementation reference\n\nEvery parsed C/C++ source/header and available Windows resource metadata file has a reference page. Functions, declarations, operation nodes, conditions, lexical fallback and call-name links are drawn from actual source; non-code files remain in the complete inventory.\n\n" + "\n".join(index))
    write("BUILD_INDEX.md", "# Build reference\n\nAll tracked Visual Studio solution/project files parsed where hydrated.\n\n" + "\n".join("- [" + md(p) + "](" + d + ")" for p,d in project_docs))
    if parse_errors:
        write_parts("PARSER_ISSUES.md", "Parser coverage issues", "A legacy C++ parser can misinterpret MFC macros or preprocessor branches. Lexical fallback is included. These files require manual or compiler-assisted review.", [
            "## [" + md(p) + "](" + source_link(p) + ")\n" + "\n".join("- " + loc(p,a,b) + " " + kind for a,b,kind in locations) for p,locations in parse_errors
        ])
    else:
        write("PARSER_ISSUES.md", "# Parser coverage issues\n\nNo syntax errors detected by the selected grammar; this is not a compiler/build guarantee.")
    expected = [p for p in TRACKED if p.startswith("RanSource/") and Path(p).suffix.lower() in CODE]
    missed = [p for p in expected if p not in source_docs]
    counter["expected_source_code_files"] = len(expected)
    counter["source_code_not_parsed"] = len(missed)
    counter["unresolved_include_directives"] = len(unresolved_include)
    counter["ambiguous_include_directives"] = len(ambiguous_include)
    source_tree = git("rev-parse","HEAD:RanSource").decode().strip()
    client_tree = git("rev-parse","HEAD:RanClient").decode().strip()
    report = {
        "content_snapshot": SNAPSHOT, "generation_input_commit": HEAD,
        "source_tree": source_tree, "client_tree": client_tree,
        "metrics": dict(sorted(counter.items())),
        "unparsed_code_files": missed,
        "binary_text_named_files": sorted(binary_text),
        "parser_issue_files": [p for p,_ in parse_errors],
    }
    (OUT / "coverage.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    write("COVERAGE.md", "# Generated coverage report\n\nContent snapshot: " + code(SNAPSHOT) + "\n\nSource tree: " + code(source_tree) + "\n\nClient tree: " + code(client_tree) + "\n\n| Metric | Count |\n|---|---:|\n" + "\n".join("| " + md(k) + " | " + str(v) + " |" for k,v in sorted(counter.items())) + "\n\n## Unparsed code files\n\n" + ("\n".join("- " + md(p) for p in missed) or "None in the tracked C/C++ extension set.") + "\n\n## Limits\n\nNo LFS hydration, compiler binding, macro execution, binary decoding, DB restoration or runtime tests. All operations are syntactic, not independently validated semantic equations. See [parser issues](PARSER_ISSUES.md) and [unresolved includes](INCLUDE_UNRESOLVED.md).")
    write("README.md", "# Generated codebase reference\n\nContent snapshot: " + code(SNAPSHOT) + ". Generated from tracked files; do not edit pages by hand.\n\n- [Coverage](COVERAGE.md)\n- [Per-file source implementation and calculations](SOURCE_INDEX.md)\n- [Build and project membership](BUILD_INDEX.md)\n- [Symbol definition/reference candidates](SYMBOL_INDEX.md)\n- [Cross-module include edges](MODULE_EDGES.md)\n- [Reverse include references](INCLUDE_REVERSE.md)\n- [Unresolved/ambiguous includes](INCLUDE_UNRESOLVED.md)\n- [Named asset references](ASSET_REFERENCES.md)\n- [LFS object metadata](LFS_INDEX.md)\n- [Available client text structure](CLIENT_TEXT.md)\n- [Parser issues](PARSER_ISSUES.md)\n- [Human-reviewed architecture, calculations and inventory](../README.md)\n")
    print(json.dumps(report["metrics"], indent=2))


def main():
    if not TRACKED or not (ROOT / "RanSource").is_dir() or not (ROOT / "RanClient").is_dir():
        raise SystemExit("Run against the complete imported repository")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    scan()
    write_symbols()
    write_includes()
    write_assets()
    write_indexes()
    if counter["source_code_not_parsed"]:
        print("WARNING: some tracked code files are binary or LFS pointers; see generated coverage.")


if __name__ == "__main__":
    main()
