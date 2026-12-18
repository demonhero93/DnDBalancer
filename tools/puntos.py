"""Genera el inventario de ganchos consultados e implementados en dnd_sim."""

from __future__ import annotations

import argparse
import ast
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "dnd_sim"
OUTPUT = ROOT / "docs" / "puntos_de_extension.md"
HOOKS_BASE = PACKAGE / "rules" / "traits" / "base.py"


@dataclass(frozen=True)
class CallContext:
    call: ast.Call
    function: ast.FunctionDef | ast.AsyncFunctionDef | None
    function_name: str


class CallCollector(ast.NodeVisitor):
    """Conserva el método que contiene cada llamada del árbol AST."""

    def __init__(self) -> None:
        self.functions: list[ast.FunctionDef | ast.AsyncFunctionDef] = []
        self.classes: list[str] = []
        self.calls: list[CallContext] = []

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        self.classes.append(node.name)
        self.generic_visit(node)
        self.classes.pop()

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self.functions.append(node)
        self.generic_visit(node)
        self.functions.pop()

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self.functions.append(node)
        self.generic_visit(node)
        self.functions.pop()

    def visit_Call(self, node: ast.Call) -> None:
        function = self.functions[-1] if self.functions else None
        names = self.classes + [f.name for f in self.functions]
        self.calls.append(CallContext(node, function, ".".join(names) or "módulo"))
        self.generic_visit(node)


def _call_name(node: ast.expr) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return None


def _assigned_names(target: ast.expr) -> set[str]:
    return {node.id for node in ast.walk(target) if isinstance(node, ast.Name)}


def _string_values(
    expression: ast.expr,
    scope: ast.FunctionDef | ast.AsyncFunctionDef,
    assignments: dict[str, list[ast.expr]],
    seen: frozenset[str] = frozenset(),
) -> set[str]:
    if isinstance(expression, ast.Constant) and isinstance(expression.value, str):
        return {expression.value}
    if isinstance(expression, ast.IfExp):
        return _string_values(expression.body, scope, assignments, seen) | _string_values(
            expression.orelse, scope, assignments, seen
        )
    if isinstance(expression, ast.Name) and expression.id not in seen:
        values: set[str] = set()
        for value in assignments.get(expression.id, []):
            values.update(_string_values(value, scope, assignments, seen | {expression.id}))
        return values
    return set()


def _scope_assignments(
    scope: ast.FunctionDef | ast.AsyncFunctionDef,
) -> dict[str, list[ast.expr]]:
    assignments: dict[str, list[ast.expr]] = defaultdict(list)
    for node in ast.walk(scope):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                for name in _assigned_names(target):
                    assignments[name].append(node.value)
        elif isinstance(node, ast.AnnAssign) and node.value is not None:
            for name in _assigned_names(node.target):
                assignments[name].append(node.value)
    return assignments


def _hook_registry() -> set[str]:
    tree = ast.parse(HOOKS_BASE.read_text(encoding="utf-8"))
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        if not any(
            isinstance(target, ast.Name) and target.id == "HOOK_NAMES" for target in node.targets
        ):
            continue
        return set(ast.literal_eval(node.value))
    return set()


def _parent_map(tree: ast.AST) -> dict[ast.AST, ast.AST]:
    return {child: parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}


def _collect_consumers() -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    consumers: dict[str, set[str]] = defaultdict(set)
    mechanisms: dict[str, set[str]] = defaultdict(set)

    for path in sorted(PACKAGE.rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        collector = CallCollector()
        collector.visit(tree)
        parents = _parent_map(tree)
        relpath = path.relative_to(ROOT).as_posix()
        contexts_by_scope: dict[int, list[CallContext]] = defaultdict(list)
        for context in collector.calls:
            if context.function is not None:
                contexts_by_scope[id(context.function)].append(context)

        for context in collector.calls:
            call = context.call
            name = _call_name(call.func)
            location = f"`{relpath}:{context.function_name}:{call.lineno}`"

            if (
                name in {"hooks", "_hooks"}
                and len(call.args) >= 2
                and (context.function is None or context.function.name not in {"hooks", "_hooks"})
            ):
                values = (
                    _string_values(
                        call.args[1], context.function, _scope_assignments(context.function)
                    )
                    if context.function is not None
                    else set()
                )
                for hook in values:
                    consumers[hook].add(location)
                    mechanisms[hook].add("HOOK_NAMES")

        for context in collector.calls:
            call = context.call
            if _call_name(call.func) != "getattr" or len(call.args) < 2:
                continue
            location = f"`{relpath}:{context.function_name}:{call.lineno}`"
            attr = call.args[1]
            if not isinstance(attr, ast.Constant) or not isinstance(attr.value, str):
                continue
            hook = attr.value
            parent = parents.get(call)
            invoked = isinstance(parent, ast.Call) and parent.func is call
            if not invoked and isinstance(parent, (ast.Assign, ast.AnnAssign)):
                targets = parent.targets if isinstance(parent, ast.Assign) else [parent.target]
                assigned = set().union(*(_assigned_names(t) for t in targets))
                if context.function is not None:
                    scope_calls = contexts_by_scope[id(context.function)]
                    invoked = any(
                        candidate.call is not call
                        and isinstance(candidate.call.func, ast.Name)
                        and candidate.call.func.id in assigned
                        and candidate.call.lineno > call.lineno
                        for candidate in scope_calls
                    )
            if invoked:
                consumers[hook].add(location)
                mechanisms[hook].add("getattr")

    return consumers, mechanisms


def _implementations(names: set[str]) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    implementations: dict[str, set[str]] = defaultdict(set)
    defaults: dict[str, set[str]] = defaultdict(set)
    for path in sorted(PACKAGE.rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        relpath = path.relative_to(ROOT).as_posix()
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef):
                continue
            for member in node.body:
                if not isinstance(member, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                if member.name not in names:
                    continue
                entry = f"`{node.name}` ({relpath}:{member.lineno})"
                if node.name == "Trait" and path == HOOKS_BASE:
                    defaults[member.name].add(entry)
                else:
                    implementations[member.name].add(entry)
    return implementations, defaults


def render() -> str:
    consumers, mechanisms = _collect_consumers()
    registry = _hook_registry()
    names = registry | set(consumers)
    implementations, defaults = _implementations(names)
    rows = [
        "# Puntos de extensión de dnd_sim",
        "",
        "Generado por `python tools/puntos.py`. El inventario combina el",
        "registro `HOOK_NAMES`, las llamadas a `hooks()` y los `getattr()`",
        "que el código invoca como métodos. Los nombres dinámicos simples,",
        "como el par de ganchos de turno, se resuelven desde el AST.",
        "",
        "| Punto | Despacho | Quién lo consulta | Quién lo implementa |",
        "|---|---|---|---|",
    ]
    for name in sorted(names):
        channels = sorted(mechanisms.get(name, set()))
        if name in registry and "HOOK_NAMES" not in channels:
            channels.insert(0, "HOOK_NAMES")
        mechanism = ", ".join(f"`{item}`" for item in dict.fromkeys(channels)) or "`getattr`"
        callers = ", ".join(sorted(consumers.get(name, set()))) or "— (sin llamada resuelta)"
        providers = sorted(implementations.get(name, set()))
        default = sorted(defaults.get(name, set()))
        if providers and default:
            providers.extend(f"{item} (no-op por defecto)" for item in default)
        elif not providers and default:
            providers = [f"Sin override; {item} (no-op)" for item in default]
        implementers = ", ".join(providers) or "— (sin implementación de clase encontrada)"
        rows.append(f"| `{name}` | {mechanism} | {callers} | {implementers} |")
    rows.extend(
        [
            "",
            "`HOOK_NAMES` define los ganchos de rasgo validados por",
            "`dnd_sim.rules.traits.hooks`. Los puntos encontrados por `getattr`",
            "pueden ser duck-typing fuera de ese registro.",
            "",
        ]
    )
    return "\n".join(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="falla si el documento generado está desactualizado"
    )
    args = parser.parse_args()
    content = render()
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != content:
            print(f"Desactualizado: ejecuta python tools/puntos.py para escribir {OUTPUT}")
            return 1
        print("OK puntos_de_extension.md")
        return 0
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(content, encoding="utf-8", newline="")
    print(f"OK {OUTPUT.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
