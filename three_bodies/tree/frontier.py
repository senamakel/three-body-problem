"""Print the open frontier of the Leaf B proof tree: the named `sorry`s under each node.

    uv run python three_bodies/tree/frontier.py               # the tree, with counts
    uv run python three_bodies/tree/frontier.py --list        # and each open step
    uv run python three_bodies/tree/frontier.py --node S2 --list
    uv run python three_bodies/tree/frontier.py --depth 3

It checks `node_d.totum.py` with totum, and so every leaf program that the tree calls, just as
`totum --sorries` does for the general theorem. It then reads the tree from the bodies of the
`node_*` and `leaf_*` theorems of `three_bodies/tree/`. The number after a node is how many
distinct named `sorry`s it rests on. One `sorry` can sit under two nodes, if two leaves call it.

It also fails, with exit code 1, if a `node_*` theorem holds a `sorry` of its own.
"""

import argparse
import ast
import contextlib
import io
import os
import sys
from pathlib import Path

from totum.checking.library import check_once

TREE = Path(__file__).resolve().parent
ROOT = TREE / "node_d.totum.py"


def _calls(function: ast.FunctionDef, aliases: dict[str, str]) -> list[tuple[str, str]]:
    """The theorems of the tree that a theorem calls, as (module, name), in order."""
    found = []
    calls = [node for node in ast.walk(function) if isinstance(node, ast.Call)]
    for call in sorted(calls, key=lambda node: (node.lineno, node.col_offset)):
        target = call.func
        if isinstance(target, ast.Name):
            found.append(("", target.id))
        elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name):
            module = aliases.get(target.value.id)
            if module:
                found.append((module, target.attr))
    return found


def _read_tree() -> dict[tuple[str, str], tuple[list[tuple[str, str]], str, bool]]:
    """For each node or leaf theorem: its children, the first line of its docstring, a `sorry`."""
    tree = {}
    for path in sorted(TREE.glob("node_*.totum.py")):
        module = path.name.removesuffix(".totum.py")
        source = ast.parse(path.read_text(encoding="utf-8"))
        aliases = {}
        for statement in source.body:
            if (
                isinstance(statement, ast.Assign)
                and isinstance(statement.value, ast.Call)
                and isinstance(statement.value.func, ast.Name)
                and statement.value.func.id == "use"
            ):
                name = statement.value.args[0].value
                if name.startswith("node_"):
                    aliases[statement.targets[0].id] = name
        for function in source.body:
            if not isinstance(function, ast.FunctionDef):
                continue
            if not function.name.startswith(("node_", "leaf_")):
                continue
            calls = [
                (other or module, name)
                for other, name in _calls(function, aliases)
                if name.startswith(("node_", "leaf_"))
            ]
            own_sorry = any(
                isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == "sorry"
                for c in ast.walk(function)
            )
            line = (ast.get_docstring(function) or function.name).splitlines()[0]
            tree[(module, function.name)] = (calls, line, own_sorry)
    return tree


def main() -> int:
    """Check the tree and print it."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--list", action="store_true", help="print each open step under its leaf")
    parser.add_argument("--depth", type=int, default=99, help="print nodes to this depth only")
    parser.add_argument("--node", default="D", help="start at this node, such as S2 or H4")
    options = parser.parse_args()

    tree = _read_tree()
    # Some leaf programs print as they are checked; keep that out of the frontier.
    with contextlib.redirect_stdout(io.StringIO()):
        results = {path.name.removesuffix(".totum.py"): check_once(path) for path in [ROOT]}
        for module in {module for module, _ in tree}:
            results[module] = check_once(TREE / f"{module}.totum.py")
    problems = [p for result in results.values() for p in result.problems]
    if problems:
        for problem in problems:
            print(f"error: {problem.line}: {problem.message}", file=sys.stderr)
        return 1
    theorems = {
        (module, theorem.name): theorem
        for module, result in results.items()
        for theorem in result.theorems
    }

    bad = [name for (module, name), (_, _, own) in tree.items() if own and name.startswith("node_")]
    for name in bad:
        print(f"error: node theorem '{name}' holds a sorry of its own", file=sys.stderr)

    def gaps(key):
        return {(g.file, g.line, g.why, g.claim) for g in theorems[key].evidence.sorry}

    def show(key, depth):
        calls, line, _ = tree[key]
        name = key[1]
        mine = gaps(key)
        label = line if name.startswith("node_") else f"{name.removeprefix('leaf_')}"
        if depth <= options.depth:
            print(f"{'  ' * depth}{label}  [{len(mine)} open]")
        if name.startswith("leaf_"):
            if options.list and depth <= options.depth:
                for file, number, why, claim in sorted(mine):
                    place = os.path.relpath(file, TREE.parent.parent)
                    print(f"{'  ' * (depth + 1)}- {place}:{number} {claim}: {why}")
            return
        for child in calls:
            if child in tree:
                show(child, depth + 1)

    start = next(
        (key for key in tree if key[1] == f"node_{options.node.lower()}"),
        None,
    )
    if start is None:
        print(f"error: no node '{options.node}' in the tree", file=sys.stderr)
        return 1
    show(start, 0)
    every = gaps(start)
    print(f"\n{len(every)} distinct open steps under {options.node}.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
