#!/usr/bin/env python3
"""Generátor Python kódu z C# SDK iDokladu (https://github.com/Solitea/IdokladSdk).

Vygeneruje:
    idoklad/enums.py                    – všechny enumy (Enums/ + enumy v Models/)
    idoklad/models/<skupina>.py         – datové modely (dataclasses) s validací
    idoklad/models/__init__.py          – re-export všech modelů
    idoklad/requests/filters.py         – filtry pro List().filter(...)
    idoklad/requests/sorts.py           – řazení pro List().sort(...)
    idoklad/requests/expands.py         – expandy pro Detail().include(...)
    idoklad/requests/registry.py        – mapování List/Detail tříd na modely, filtry, sorty, expandy

Použití:
    git clone --depth 1 https://github.com/Solitea/IdokladSdk.git /tmp/sdk
    python3 tools/generate_from_sdk.py /tmp/sdk

Ruční kód (klienti, jádro) se negeneruje.
"""

from __future__ import annotations

import keyword
import re
import subprocess
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "idoklad"

WARNINGS: List[str] = []
# C# název -> (namespace primární třídy, namespace přejmenované, nový Python název)
DUPLICATES: Dict[str, Tuple[str, str, str]] = {}


def py_member(name: str) -> str:
    """Název členu enumu v Pythonu (None -> None_)."""
    return name + "_" if keyword.iskeyword(name) else name


def warn(msg: str) -> None:
    WARNINGS.append(msg)


# ============================================================================ utilitky
def snake(name: str) -> str:
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s).lower()
    s = re.sub(r"_+", "_", s)
    if keyword.iskeyword(s):
        s += "_"
    return s


def strip_comments(src: str) -> str:
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c == '"' or (c == "@" and i + 1 < n and src[i + 1] == '"'):
            # řetězec
            verbatim = c == "@"
            j = i + (2 if verbatim else 1)
            while j < n:
                if verbatim and src[j] == '"' and j + 1 < n and src[j + 1] == '"':
                    j += 2
                    continue
                if not verbatim and src[j] == "\\":
                    j += 2
                    continue
                if src[j] == '"':
                    break
                j += 1
            out.append(src[i : j + 1])
            i = j + 1
        elif src.startswith("//", i):
            j = src.find("\n", i)
            i = n if j < 0 else j
        elif src.startswith("/*", i):
            j = src.find("*/", i)
            i = n if j < 0 else j + 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def match_brace(s: str, start: int) -> int:
    """Index odpovídající '}' k '{' na pozici start."""
    depth, i, n = 0, start, len(s)
    while i < n:
        c = s[i]
        if c == '"':
            i += 1
            while i < n and s[i] != '"':
                i += 2 if s[i] == "\\" else 1
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("unbalanced braces")


def split_args(s: str) -> List[str]:
    out, depth, cur, i = [], 0, [], 0
    while i < len(s):
        c = s[i]
        if c == '"':
            j = i + 1
            while j < len(s) and s[j] != '"':
                j += 2 if s[j] == "\\" else 1
            cur.append(s[i : j + 1])
            i = j + 1
            continue
        if c in "([{<":
            depth += 1
        elif c in ")]}>":
            depth -= 1
        if c == "," and depth == 0:
            out.append("".join(cur).strip())
            cur = []
        else:
            cur.append(c)
        i += 1
    if "".join(cur).strip():
        out.append("".join(cur).strip())
    return out


TYPE_DECL = re.compile(
    r"(?:public|internal)\s+(?:(?:abstract|sealed|partial|static|readonly)\s+)*(class|enum|struct|interface)\s+"
    r"([A-Za-z_][A-Za-z0-9_]*)(<[^>{]*>)?\s*(?::\s*([^{]+?))?\s*(?:where[^{]*)?\{"
)


def iter_types(src: str):
    """(kind, name, generic, bases, body) pro typy na nejvyšší úrovni i vnořené."""
    pos = 0
    while True:
        m = TYPE_DECL.search(src, pos)
        if not m:
            return
        brace = m.end() - 1
        end = match_brace(src, brace)
        body = src[brace + 1 : end]
        yield m.group(1), m.group(2), m.group(3), [b.strip() for b in split_args(m.group(4) or "")], body
        # vnořené typy
        yield from iter_types(body)
        pos = end + 1


def statements(body: str) -> List[str]:
    """Rozdělí tělo třídy na příkazy na úrovni 0 (vlastnosti včetně akcesorů a inicializace)."""
    out, cur, i, n = [], [], 0, len(body)
    while i < n:
        c = body[i]
        if c == '"':
            j = i + 1
            while j < n and body[j] != '"':
                j += 2 if body[j] == "\\" else 1
            cur.append(body[i : j + 1])
            i = j + 1
            continue
        if c == "[":
            # atribut – může obsahovat cokoliv
            depth, j = 0, i
            while j < n:
                if body[j] == '"':
                    k = j + 1
                    while k < n and body[k] != '"':
                        k += 2 if body[k] == "\\" else 1
                    j = k
                elif body[j] == "[":
                    depth += 1
                elif body[j] == "]":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            cur.append(body[i : j + 1])
            i = j + 1
            continue
        if c == "{":
            end = match_brace(body, i)
            cur.append(body[i : end + 1])
            i = end + 1
            # vlastnost s inicializací: { get; set; } = ...;
            rest = body[i:]
            m = re.match(r"\s*=", rest)
            if m:
                j = body.find(";", i)
                cur.append(body[i : j + 1])
                i = j + 1
            out.append("".join(cur).strip())
            cur = []
            continue
        if c == ";":
            cur.append(c)
            out.append("".join(cur).strip())
            cur = []
            i += 1
            continue
        cur.append(c)
        i += 1
    if "".join(cur).strip():
        out.append("".join(cur).strip())
    return [s for s in out if s]


def split_attributes(stmt: str) -> Tuple[List[str], str]:
    attrs, s = [], stmt.lstrip()
    while s.startswith("["):
        depth, j = 0, 0
        while j < len(s):
            if s[j] == '"':
                k = j + 1
                while k < len(s) and s[k] != '"':
                    k += 2 if s[k] == "\\" else 1
                j = k
            elif s[j] == "[":
                depth += 1
            elif s[j] == "]":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        inner = s[1:j]
        attrs.extend(split_args(inner))
        s = s[j + 1 :].lstrip()
    return attrs, s


PROP = re.compile(
    r"^public\s+(?:(?:virtual|override|new|static|abstract)\s+)*([A-Za-z_][\w<>,\s\.\?\[\]]*?)\s+([A-Za-z_]\w*)\s*\{(.*)\}\s*(?:=\s*(.+?);)?$",
    re.S,
)


# ============================================================================ načtení SDK
class Enum_:
    def __init__(self, name: str, members: List[Tuple[str, str]], file: Path) -> None:
        self.name, self.members, self.file = name, members, file
        self.values: Dict[str, int] = {}


class Prop:
    def __init__(self, ctype: str, name: str, attrs: List[str], init: Optional[str]) -> None:
        self.ctype, self.name, self.attrs, self.init = ctype.strip(), name, attrs, init


class Class_:
    def __init__(self, name: str, bases: List[str], props: List[Prop], file: Path, group: str,
                 namespace: str = "", usings: Tuple[str, ...] = ()) -> None:
        self.name, self.bases, self.props, self.file, self.group = name, bases, props, file, group
        self.namespace, self.usings = namespace, usings
        self.type_alias: Dict[str, str] = {}  # C# název typu -> Python název (kvůli duplicitám)


def load_sdk(sdk: Path):
    src_root = sdk / "IdokladSdk"
    enums: Dict[str, Enum_] = OrderedDict()
    classes: Dict[str, Class_] = OrderedDict()
    req_classes: Dict[str, Tuple[List[str], str, Path]] = OrderedDict()
    for path in sorted(src_root.rglob("*.cs")):
        rel = path.relative_to(src_root)
        top = rel.parts[0]
        if top not in ("Enums", "Models", "Requests"):
            continue
        src = strip_comments(path.read_text(encoding="utf-8-sig"))
        ns_m = re.search(r"namespace\s+([\w\.]+)", src)
        namespace = ns_m.group(1) if ns_m else ""
        usings = tuple(re.findall(r"^using\s+([\w\.]+)\s*;", src, re.M))
        for kind, name, generic, bases, body in iter_types(src):
            if kind == "enum":
                members = []
                for part in split_args(body):
                    part = part.strip()
                    if not part:
                        continue
                    _, part = split_attributes(part)
                    if "=" in part:
                        k, v = part.split("=", 1)
                        members.append((k.strip(), v.strip()))
                    else:
                        members.append((part.strip(), ""))
                if name in enums:
                    warn(f"duplicitní enum {name} ({rel})")
                enums[name] = Enum_(name, members, rel)
            elif kind == "class" and top == "Models" and not generic:
                props = []
                for stmt in statements(body):
                    attrs, sig = split_attributes(stmt)
                    m = PROP.match(sig)
                    if not m:
                        continue
                    ctype, pname, accessors, init = m.groups()
                    acc = re.sub(r"\s+", " ", accessors)
                    if "get" not in acc:
                        continue
                    if "set" not in acc and "init" not in acc:
                        # jen getter (výpočet) – Newtonsoft by serializoval, ale API ho nevrací
                        if "=>" in acc or "return" in acc:
                            continue
                    props.append(Prop(ctype, pname, attrs, init))
                group = rel.parts[1] if len(rel.parts) > 2 else "common"
                cls = Class_(name, bases, props, rel, group, namespace, usings)
                if name in classes:
                    # duplicitní název v jiném namespace: primární je ten, jehož složka je v názvu třídy
                    other = classes[name]
                    keep, rename = (other, cls) if other.group in name else (cls, other)
                    new_name = rename.group + name
                    DUPLICATES[name] = (keep.namespace, rename.namespace, new_name)
                    rename.name = new_name
                    classes[name] = keep
                    classes[new_name] = rename
                else:
                    classes[name] = cls
            elif kind == "class" and top == "Requests":
                req_classes[name] = (bases, body, rel)
    return enums, classes, req_classes


# ============================================================================ enumy
def resolve_enums(enums: Dict[str, Enum_]) -> None:
    def value_of(expr: str, enum: Enum_, idx: int, prev: Optional[int]) -> int:
        expr = expr.strip()
        if not expr:
            return 0 if prev is None else prev + 1
        expr = re.sub(r"\(\s*(?:int|byte|short)\s*\)", "", expr).strip()
        if re.fullmatch(r"-?\d+", expr):
            return int(expr)
        if re.fullmatch(r"0x[0-9A-Fa-f]+", expr):
            return int(expr, 16)
        m = re.fullmatch(r"([A-Za-z_]\w*)\.([A-Za-z_]\w*)", expr)
        if m and m.group(1) in enums:
            other = enums[m.group(1)]
            if not other.values:
                resolve(other)
            return other.values[m.group(2)]
        if expr in enum.values:
            return enum.values[expr]
        m = re.fullmatch(r"1\s*<<\s*(\d+)", expr)
        if m:
            return 1 << int(m.group(1))
        if "|" in expr:
            return eval_or(expr, enum)
        raise ValueError(f"neznámá hodnota enumu {enum.name}: {expr}")

    def eval_or(expr: str, enum: Enum_) -> int:
        total = 0
        for part in expr.split("|"):
            total |= value_of(part, enum, 0, None)
        return total

    def resolve(enum: Enum_) -> None:
        prev = None
        for idx, (k, v) in enumerate(enum.members):
            val = value_of(v, enum, idx, prev)
            enum.values[k] = val
            prev = val

    for e in enums.values():
        if not e.values:
            resolve(e)


def gen_enums(enums: Dict[str, Enum_]) -> str:
    lines = [
        '"""Enumy iDoklad API – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""',
        "",
        "from enum import IntEnum",
        "",
    ]
    for e in enums.values():
        lines.append("")
        lines.append(f"class {e.name}(IntEnum):")
        if not e.values:
            lines.append("    pass")
        seen = set()
        for k, v in e.values.items():
            name = k + "_" if keyword.iskeyword(k) else k
            if name in seen:
                continue
            seen.add(name)
            lines.append(f"    {name} = {v}")
        lines.append("")
    lines.append("")
    lines.append("__all__ = [" + ", ".join(repr(e.name) for e in enums.values()) + "]")
    return "\n".join(lines) + "\n"


# ============================================================================ typy
SIMPLE = {
    "string": "str", "int": "int", "long": "int", "short": "int", "byte": "int", "uint": "int",
    "decimal": "decimal", "double": "float", "float": "float", "bool": "bool",
    "DateTime": "datetime", "DateTimeOffset": "datetime", "Guid": "str", "object": "any",
    "TimeSpan": "str", "char": "str",
}
VALUE_TYPES = {"int", "long", "short", "byte", "uint", "decimal", "double", "float", "bool", "DateTime", "DateTimeOffset", "Guid", "TimeSpan", "char"}
LIST_GENERICS = ("List", "IList", "IEnumerable", "ICollection", "IReadOnlyList", "IReadOnlyCollection", "HashSet")


class TypeInfo:
    def __init__(self, spec: str, nullable: bool, nullable_property: bool, value_type: Optional[str], py: str):
        self.spec, self.nullable, self.nullable_property, self.value_type, self.py = spec, nullable, nullable_property, value_type, py


def resolve_class_name(name: str, owner: Optional[Class_]) -> str:
    if name in DUPLICATES and owner is not None:
        primary_ns, renamed_ns, new_name = DUPLICATES[name]
        if owner.namespace == renamed_ns or (renamed_ns in owner.usings and primary_ns not in owner.usings
                                             and owner.namespace != primary_ns):
            return new_name
    return name


CURRENT_OWNER: List[Optional[Class_]] = [None]


def parse_type(ctype: str, enums, classes) -> TypeInfo:
    t = re.sub(r"\s+", "", ctype)
    t = t.replace("System.", "")
    nullable = False
    nprop = False
    m = re.fullmatch(r"NullableProperty<(.+)>", t)
    if m:
        nprop, t = True, m.group(1)
        nullable = True
    if t.endswith("?"):
        nullable, t = True, t[:-1]
    if t == "byte[]":
        return TypeInfo("bytes", True, nprop, None, "Optional[bytes]")
    if t.endswith("[]"):
        inner = parse_type(t[:-2], enums, classes)
        return TypeInfo(f"list:{inner.spec}", True, nprop, None, f"Optional[List[{inner.py_inner()}]]" if hasattr(inner, "py_inner") else f"Optional[List[{_py_inner(inner.spec)}]]")
    m = re.fullmatch(r"(\w+)<(.+)>", t)
    if m and m.group(1) in LIST_GENERICS:
        inner = parse_type(m.group(2), enums, classes)
        return TypeInfo(f"list:{inner.spec}", True, nprop, None, f"Optional[List[{_py_inner(inner.spec)}]]")
    if m and m.group(1) in ("Dictionary", "IDictionary"):
        return TypeInfo("any", True, nprop, None, "Optional[Dict[str, Any]]")
    if t in SIMPLE:
        spec = SIMPLE[t]
        vt = t if (t in VALUE_TYPES and not nullable) else None
        return TypeInfo(spec, nullable or vt is None, nprop, vt, f"{'Optional[' if (nullable or vt is None) else ''}{_py_inner(spec)}{']' if (nullable or vt is None) else ''}")
    if t in enums:
        vt = None if nullable else "enum"
        py = _py_inner(f"enum:{t}")
        return TypeInfo(f"enum:{t}", nullable, nprop, vt, f"Optional[{py}]" if nullable else py)
    t = resolve_class_name(t, CURRENT_OWNER[0]) if t in classes else t
    if t in classes:
        return TypeInfo(f"model:{t}", True, nprop, None, f"Optional[{t!r}]".replace("'", '"'))
    warn(f"neznámý typ {ctype}")
    return TypeInfo("any", True, nprop, None, "Any")


def _py_inner(spec: str) -> str:
    if spec.startswith("list:"):
        return f"List[{_py_inner(spec[5:])}]"
    if spec.startswith("model:"):
        return f'"{spec[6:]}"'
    if spec.startswith("enum:"):
        return f"Union[E.{spec[5:]}, int]"
    return {"int": "int", "decimal": "Decimal", "float": "float", "str": "str", "bool": "bool",
            "datetime": "Union[datetime, date]", "bytes": "bytes", "any": "Any"}[spec]


# ============================================================================ atributy -> validátory
CONSTANTS = {
    "Constants.DefaultDateTimeString": '"1753-1-1"',
    "int.MaxValue": "2147483647",
    "double.MaxValue": "1.7976931348623157e308",
    "decimal.MaxValue": "Decimal('79228162514264337593543950335')",
    "Constants.MaxDocumentNumberLength": "10",
}
IGNORED_ATTRS = {"JsonConverter", "Obsolete", "DataType", "JsonProperty", "JsonIgnore", "UtcDateTime", "EditorBrowsable",
                 "SuppressMessage", "DebuggerDisplay", "Description", "DefaultValue"}
VALIDATOR_NAMES = {
    "Required", "StringLength", "NullableForeignKey", "RequiredNonDefault", "DateGreaterOrEqualThan", "NotEmptyString",
    "Range", "RequiredIf", "MinCollectionLength", "DecimalRange", "BankAccountNumber", "DateGreaterThanOrEqualThanAnotherDate",
    "RequiredIfHasValue", "CollectionRange", "NullIf", "RegularExpression", "NullableRange", "CopyCountEndOnRecurringInvoice",
    "CannotEqualIf", "IssueLastDayOfMonthOnRecurringInvoice", "Iban", "DateOfEndOnRecurringInvoice", "VatIdentificationNumberSk",
    "VatIdentificationNumber", "ReceivedInvoiceRequiredId", "NullOrEmptyStringIf", "LogoAndSignatureExtension", "EmailCollection",
    "Email", "DecimalZeroOrDefaultIf", "DecimalGreaterThanZero", "DateGreaterOrEqualThanToday", "Color", "CannotEqual",
    "ReceivedInvoiceMaturityDate", "NumericSequenceNumberFormat", "MinValue", "IdentificationNumberPost", "IdentificationNumberPatch",
    "DateTime",
}
# pozicní argumenty -> názvy kwargs (kvůli čitelnosti) se nepoužívají; mapujeme jen pojmenované
NAMED_KW = {"MinimumLength": "minimum_length", "AllowEmptyStrings": "allow_empty_strings", "ErrorMessage": "error_message",
            "AllowZeroForTaxDocument": "allow_zero_for_tax_document", "AllowNull": "allow_null"}


def convert_expr(expr: str, enums) -> str:
    e = expr.strip()
    if e in CONSTANTS:
        return CONSTANTS[e]
    if e in ("true", "false"):
        return "True" if e == "true" else "False"
    if e == "null":
        return "None"
    m = re.fullmatch(r"nameof\(\s*(?:[\w\.]+\.)?(\w+)\s*\)", e)
    if m:
        return repr(m.group(1))
    m = re.fullmatch(r"typeof\(\s*(\w+)\s*\)", e)
    if m:
        return repr(m.group(1))
    m = re.fullmatch(r'@?"((?:[^"\\]|\\.|"")*)"', e, re.S)
    if m:
        s = m.group(1)
        if e.startswith("@"):
            s = s.replace('""', '"')
            return "r" + repr(s) if "\\" in s else repr(s)
        return repr(bytes(s, "utf-8").decode("unicode_escape")) if "\\" in s else repr(s)
    m = re.fullmatch(r"(-?\d+(?:\.\d+)?)([mMdDfF]?)", e)
    if m:
        num, suf = m.groups()
        if suf in ("m", "M"):
            return f"Decimal({num!r})"
        return num
    m = re.fullmatch(r"(\w+)\.(\w+)", e)
    if m and m.group(1) in enums:
        return f"E.{m.group(1)}.{py_member(m.group(2))}"
    m = re.fullmatch(r"\(\s*\w+\s*\)\s*(.+)", e)
    if m:
        return convert_expr(m.group(1), enums)
    raise ValueError(e)


def convert_attr(attr: str, enums) -> Optional[str]:
    m = re.fullmatch(r"(\w+)(?:Attribute)?\s*(?:\((.*)\))?", attr.strip(), re.S)
    if not m:
        warn(f"nečitelný atribut {attr}")
        return None
    name, args = m.group(1), m.group(2)
    if name in IGNORED_ATTRS:
        return None
    if name not in VALIDATOR_NAMES:
        warn(f"neznámý atribut {name}")
        return None
    pyname = "DateTimeRange" if name == "DateTime" else name
    parts = []
    if args and args.strip():
        for a in split_args(args):
            km = re.fullmatch(r"(\w+)\s*(?:=|:)\s*(.+)", a, re.S)
            if km and not a.lstrip().startswith(("nameof", '"', "@")) and "==" not in a:
                key = NAMED_KW.get(km.group(1)) or NAMED_KW.get(km.group(1)[:1].upper() + km.group(1)[1:])
                if key is None:
                    warn(f"neznámý pojmenovaný argument {km.group(1)} v {attr}")
                    continue
                parts.append(f"{key}={convert_expr(km.group(2), enums)}")
            else:
                parts.append(convert_expr(a, enums))
    if name == "Range" and parts and parts[0] in ("'decimal'", "'DateTime'", "'double'", "'int'"):
        typ = parts.pop(0)
        parts.append(f"type={typ}")
    if name == "MinValue" and parts and parts[0] in ("'decimal'", "'int'"):
        typ = parts.pop(0)
        parts.append(f"type={typ}")
    if name == "DateTime" and parts:
        warn(f"DateTime atribut s argumenty {attr} – použit výchozí rozsah")
        parts = []
    return f"V.{pyname}({', '.join(parts)})"


# ============================================================================ modely
def py_default(prop: Prop, ti: TypeInfo, enums) -> Tuple[str, Optional[str]]:
    """(default, default_factory)"""
    if prop.init:
        init = prop.init.strip()
        if init in ("true", "false"):
            return ("True" if init == "true" else "False"), None
        if re.fullmatch(r"-?\d+(\.\d+)?[mM]?", init):
            return (f"Decimal({init.rstrip('mM')!r})" if ti.spec == "decimal" else init.rstrip("mM")), None
        if re.match(r"new\s+(List|HashSet)<", init) or init.startswith("Array.Empty") or init.startswith("new List"):
            return "None", "list"
        if re.fullmatch(r"(\w+)\.(\w+)", init) and init.split(".")[0] in enums:
            en, mem = init.split(".")
            return f"E.{en}.{py_member(mem)}", None
        if init.startswith('"'):
            return convert_expr(init, enums), None
        warn(f"nepodporovaná inicializace {prop.name} = {init}")
    if ti.nullable or ti.value_type is None:
        return "None", None
    vt = ti.value_type
    if vt in ("int", "long", "short", "byte", "uint"):
        return "0", None
    if vt == "decimal":
        return "Decimal(0)", None
    if vt in ("double", "float"):
        return "0.0", None
    if vt == "bool":
        return "False", None
    if vt == "enum":
        enum = enums[ti.spec[5:]]
        zero = next((k for k, v in enum.values.items() if v == 0), None)
        return (f"E.{enum.name}.{py_member(zero)}" if zero else "0"), None
    return "None", None  # DateTime, Guid…


RESERVED_MODULES = {"base", "__init__"}


def module_name(group: str) -> str:
    m = snake(group)
    return m + "_models" if m in RESERVED_MODULES else m


def model_order(classes: Dict[str, Class_]) -> List[str]:
    order, seen = [], set()

    def visit(n: str) -> None:
        if n in seen or n not in classes:
            return
        seen.add(n)
        for b in classes[n].bases:
            b = re.sub(r"<.*>", "", b, flags=re.S).strip()
            visit(b)
        order.append(n)

    for n in classes:
        visit(n)
    return order


def gen_models(classes: Dict[str, Class_], enums) -> Dict[str, str]:
    by_group: Dict[str, List[str]] = defaultdict(list)
    for n in model_order(classes):
        by_group[module_name(classes[n].group)].append(n)

    group_of = {n: module_name(c.group) for n, c in classes.items()}
    files: Dict[str, str] = {}
    for group, names in by_group.items():
        lines = [
            f'"""Modely skupiny {group} – vygenerováno z C# SDK (tools/generate_from_sdk.py). Neupravovat ručně."""',
            "",
            "from __future__ import annotations",
            "",
            "from dataclasses import dataclass",
            "from datetime import date, datetime",
            "from decimal import Decimal",
            "from typing import Any, Dict, List, Optional, Union",
            "",
            "from .. import enums as E",
            "from .. import validation as V",
            "from .base import IdokladModel, NullableProperty, model_field, register",
        ]
        imports = set()
        for n in names:
            for b in classes[n].bases:
                b = re.sub(r"<.*>", "", b, flags=re.S).strip()
                if b in classes and group_of[b] != group:
                    imports.add((group_of[b], b))
        for g, b in sorted(imports):
            lines.append(f"from .{g} import {b}")
        lines.append("")
        for n in names:
            c = classes[n]
            bases = [resolve_class_name(re.sub(r"<.*>", "", b, flags=re.S).strip(), c) for b in c.bases]
            model_bases = [b for b in bases if b in classes]
            base = model_bases[0] if model_bases else "IdokladModel"
            lines.append("")
            lines.append("@register")
            lines.append("@dataclass")
            lines.append(f"class {n}({base}):")
            body = []
            CURRENT_OWNER[0] = c
            for p in c.props:
                ti = parse_type(p.ctype, enums, classes)
                json_name = p.name
                for a in p.attrs:
                    jm = re.fullmatch(r'JsonProperty\(\s*"(\w+)"\s*\)', a.strip())
                    if jm:
                        json_name = jm.group(1)
                validators = [v for v in (convert_attr_safe(a, enums, n, p.name) for a in p.attrs) if v]
                default, factory = py_default(p, ti, enums)
                py_ann = ti.py
                if ti.nullable_property:
                    py_ann = f"Union[{py_ann}, NullableProperty]"
                args = [repr(json_name), repr(ti.spec)]
                if factory:
                    args.append(f"default_factory={factory}")
                else:
                    args.append(default)
                if validators:
                    args.append(f"validators=({', '.join(validators)},)")
                if ti.nullable_property:
                    args.append("nullable_property=True")
                body.append(f"    {snake(p.name)}: {py_ann} = model_field({', '.join(args)})")
            if not body:
                body.append("    pass")
            lines.extend(body)
            lines.append("")
        lines.append("")
        lines.append("__all__ = [" + ", ".join(repr(n) for n in names) + "]")
        files[group] = "\n".join(lines) + "\n"
    return files


def convert_attr_safe(attr: str, enums, cls: str, prop: str) -> Optional[str]:
    try:
        return convert_attr(attr, enums)
    except ValueError as e:
        warn(f"{cls}.{prop}: nelze převést atribut [{attr}] ({e})")
        return None


# ============================================================================ requests: filtry, sorty, expandy, registry
ITEM_RE = re.compile(r"^public\s+([\w<>?,\s]+?)\s+(\w+)\s*\{[^}]*\}\s*=\s*new\s+([\w<>?,\s]+?)\s*\((.*)\)\s*;$", re.S)


def gen_requests(req_classes, enums, classes) -> Dict[str, str]:
    filters, sorts, expands = OrderedDict(), OrderedDict(), OrderedDict()
    lists, details = OrderedDict(), OrderedDict()
    for name, (bases, body, rel) in req_classes.items():
        base0 = bases[0] if bases else ""
        bname = re.sub(r"<.*>", "", base0, flags=re.S).strip()
        items = []
        for stmt in statements(body):
            _, sig = split_attributes(stmt)
            m = ITEM_RE.match(sig)
            if m:
                ptype, pname, ntype, arg = m.groups()
                try:
                    json = eval(convert_expr(arg, enums))  # noqa: S307 – vlastní výstup
                except Exception:  # noqa: BLE001
                    warn(f"{name}.{pname}: nelze přečíst název {arg}")
                    continue
                items.append((pname, re.sub(r"\s+", "", ntype), json))
        is_filter = name.endswith("Filter") or bname in ("IdFilter",) or bname.endswith("Filter")
        is_sort = name.endswith("Sort") or bname in ("IdSort",) or bname.endswith("Sort")
        if bname == "ExpandableEntity" or (bname.endswith("Expand") and name.endswith("Expand")):
            props = []
            for stmt in statements(body):
                _, sig = split_attributes(stmt)
                pm = re.match(r"^public\s+(\w+)\s+(\w+)\s*\{", sig)
                if pm:
                    props.append((pm.group(2), pm.group(1)))
            expands[name] = (bname if bname != "ExpandableEntity" else None, props)
        elif is_filter and (items or bname):
            filters[name] = (bname if bname not in ("", "object") else None, items)
        elif is_sort and (items or bname):
            sorts[name] = (bname if bname not in ("", "object") else None, items)
        if bname in ("BaseList", "BaseListCore", "BaseReportList"):
            targs = split_args(re.search(r"<(.*)>", base0, re.S).group(1)) if "<" in base0 else []
            ln = re.search(r'ListName\s*\{[^}]*\}\s*=\s*"([^"]*)"', body)
            entry = {"model": targs[2] if len(targs) > 2 else None, "filter": targs[3] if len(targs) > 3 else None,
                     "sort": targs[4] if len(targs) > 4 else None, "list_name": ln.group(1) if ln else "",
                     "base": bname, "file": str(rel)}
            lists[name] = entry
        if bname in ("ExpandableDetail", "EntityDetail", "BaseDetail", "ReportBaseDetail"):
            targs = split_args(re.search(r"<(.*)>", base0, re.S).group(1)) if "<" in base0 else []
            dn = re.search(r'DetailName\s*(?:\{[^}]*\}\s*=|=>)\s*\$?"([^"]*)"', body)
            entry = {"model": targs[2] if len(targs) > 2 else None, "expand": targs[3] if len(targs) > 3 else None,
                     "detail_name": dn.group(1) if dn else "", "base": bname, "file": str(rel)}
            details[name] = entry

    def emit_items(kind_base: str, coll: Dict, header: str, item_ctor) -> str:
        lines = [header, ""]
        order, seen = [], set()

        def visit(n):
            if n in seen or n not in coll:
                return
            seen.add(n)
            b = coll[n][0]
            if b:
                visit(b)
            order.append(n)

        for n in coll:
            visit(n)
        for n in order:
            b, its = coll[n]
            base = b if b in coll else kind_base
            lines.append("")
            lines.append(f"class {n}({base}):")
            if not its:
                lines.append("    pass")
            else:
                lines.append("    def __init__(self) -> None:")
                lines.append("        super().__init__()")
                for pname, ntype, json in its:
                    lines.append(f"        self.{snake(pname)} = {item_ctor(ntype, json)}")
            lines.append("")
        lines.append("")
        lines.append("__all__ = [" + ", ".join(repr(n) for n in order) + "]")
        return "\n".join(lines) + "\n"

    def filter_ctor(ntype: str, json: str) -> str:
        m = re.fullmatch(r"(\w+)(?:<(.+)>)?", ntype)
        cls, targ = m.group(1), m.group(2)
        return f"FI.{cls}({json!r})" + (f"  # {targ}" if targ else "")

    files = {}
    files["filters"] = emit_items(
        "FilterBase", filters,
        '"""Filtry pro List().filter(...) – vygenerováno z C# SDK. Neupravovat ručně."""\n\n'
        "from .modifiers import filters as FI\nfrom .modifiers.filters import FilterBase",
        filter_ctor,
    )
    files["sorts"] = emit_items(
        "SortBase", sorts,
        '"""Řazení pro List().sort(...) – vygenerováno z C# SDK. Neupravovat ručně."""\n\n'
        "from .modifiers.sort import SortBase, SortItem",
        lambda ntype, json: f"SortItem({json!r})",
    )
    # expandy
    lines = ['"""Expandy pro Detail().include(...) – vygenerováno z C# SDK. Neupravovat ručně."""', "",
             "from .modifiers.expand import ExpandableEntity", ""]
    for n, (b, props) in expands.items():
        lines.append("")
        lines.append(f"class {n}({b if b in expands else 'ExpandableEntity'}):")
        mapping = ", ".join(f"{snake(p)!r}: ({p!r}, {t!r})" for p, t in props)
        lines.append(f"    _children = {{{mapping}}}")
        lines.append("")
    lines.append("")
    lines.append("__all__ = [" + ", ".join(repr(n) for n in expands) + "]")
    files["expands"] = "\n".join(lines) + "\n"

    # registry
    lines = ['"""Mapování List/Detail requestů C# SDK – vygenerováno. Neupravovat ručně."""', "", "LISTS = {"]
    for n, e in lists.items():
        lines.append(f"    {n!r}: {{'model': {e['model']!r}, 'filter': {e['filter']!r}, 'sort': {e['sort']!r}, "
                     f"'list_name': {e['list_name']!r}, 'base': {e['base']!r}}},")
    lines.append("}")
    lines.append("")
    lines.append("DETAILS = {")
    for n, e in details.items():
        lines.append(f"    {n!r}: {{'model': {e['model']!r}, 'expand': {e['expand']!r}, "
                     f"'detail_name': {e['detail_name']!r}, 'base': {e['base']!r}}},")
    lines.append("}")
    files["registry"] = "\n".join(lines) + "\n"
    return files


# ============================================================================ main
def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sdk = Path(sys.argv[1]).resolve()
    enums, classes, req_classes = load_sdk(sdk)
    resolve_enums(enums)
    try:
        commit = subprocess.run(["git", "-C", str(sdk), "log", "-1", "--format=%h %cd", "--date=short"],
                                capture_output=True, text=True, check=True).stdout.strip()
    except Exception:  # noqa: BLE001
        commit = "?"

    (PKG / "enums.py").write_text(gen_enums(enums), encoding="utf-8")

    models_dir = PKG / "models"
    for old in models_dir.glob("*.py"):
        if old.name not in ("base.py", "__init__.py"):
            old.unlink()
    files = gen_models(classes, enums)
    for group, code in files.items():
        (models_dir / f"{group}.py").write_text(code, encoding="utf-8")
    init = [f'"""Datové modely iDoklad API – vygenerováno z C# SDK ({commit}). Neupravovat ručně."""', "",
            "from .base import IdokladModel, ModelValidationResult, NullableProperty, PropertyValidationResult, MODELS"]
    for group in sorted(files):
        init.append(f"from .{group} import *  # noqa: F401,F403")
    init.append("")
    init.append(f'SDK_COMMIT = "{commit}"')
    (models_dir / "__init__.py").write_text("\n".join(init) + "\n", encoding="utf-8")

    req_dir = PKG / "requests"
    req_dir.mkdir(exist_ok=True)
    for name, code in gen_requests(req_classes, enums, classes).items():
        (req_dir / f"{name}.py").write_text(code, encoding="utf-8")

    print(f"SDK {commit}: {len(enums)} enumů, {len(classes)} modelů v {len(files)} modulech")
    if WARNINGS:
        print(f"{len(WARNINGS)} varování:")
        for w in WARNINGS:
            print("  -", w)


if __name__ == "__main__":
    main()
