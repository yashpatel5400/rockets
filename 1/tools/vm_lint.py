#!/usr/bin/env python3
"""vm_lint.py - offline linter for the Space Race v18.4 onboard Python-subset VM.

Source of rules: spacerace-docs/docs_flight-vm section 1 (grammar, budgets, NOT-supported list)
plus one empirical rule from Tau Ceti's stand run (run/teststand_ascent_1.json:
"script compile error: line 17: expected RParen, got Comma" -> tuples are rejected).

    lint_source(src, entry) -> list[str]      # [] means "no known compile blocker"
    lint_source(src, entry, strict=True)      # also returns "WARN ..." lines (undocumented constructs)

entry is "step" (flight) or "step_site" (site autonomy).
ERROR = documented/observed 400 compile_error.  WARN = not in the documented supported grammar,
server behaviour UNVERIFIED (avoid it; a $0 400 compile_error is the worst case).

CLI: python3 vm_lint.py [--strict] file.py[:entry] ...   (entry guessed from the source if omitted)
"""
import ast
import sys

MAX_SOURCE_BYTES = 24576
MAX_COLLECTION = 256
MAX_RECURSION = 16

BUILTINS = {
    "abs", "fabs", "sqrt", "sin", "cos", "tan", "asin", "acos", "atan", "atan2", "hypot", "exp",
    "log", "log10", "pow", "floor", "ceil", "round", "radians", "degrees", "clamp", "min", "max",
    "sum", "len", "int", "float", "bool", "isnan", "isinf", "range",
}
MATH_CONSTS = {"pi", "e", "tau"}
# math.<fn>() is proven for sqrt/degrees/atan2/asin/sin/radians (ascent_v1/rtls_v1 passed the stand);
# assumed for the rest of the documented builtin list.
MATH_FUNCS = BUILTINS - {"clamp", "min", "max", "sum", "len", "int", "float", "bool", "range", "abs", "round"}
MATH_FUNCS_PROVEN = {"sqrt", "degrees", "atan2", "asin", "sin", "radians"}

OK_BINOPS = (ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow)
OK_AUGOPS = (ast.Add, ast.Sub, ast.Mult, ast.Div)
OK_CMPOPS = (ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.In, ast.NotIn)

BANNED_NODES = {
    ast.Lambda: "lambda",
    ast.ClassDef: "class",
    ast.Try: "try/except/finally",
    ast.With: "with",
    ast.Global: "global",
    ast.Nonlocal: "nonlocal",
    ast.Delete: "del",
    ast.Assert: "assert",
    ast.Yield: "yield",
    ast.YieldFrom: "yield from",
    ast.Raise: "raise",
    ast.AsyncFunctionDef: "async def",
    ast.AsyncFor: "async for",
    ast.AsyncWith: "async with",
    ast.Await: "await",
    ast.Tuple: "tuple (stand: 'expected RParen, got Comma'); use a list",
    ast.Set: "set literal",
    ast.ListComp: "list comprehension (not in supported grammar)",
    ast.DictComp: "dict comprehension (not in supported grammar)",
    ast.SetComp: "set comprehension",
    ast.GeneratorExp: "generator expression",
    ast.Starred: "star-unpacking",
    ast.NamedExpr: "walrus :=",
    ast.JoinedStr: "f-string",
    ast.ImportFrom: "from-import (only 'import math' is supported)",
}
for _name in ("TryStar", "Match", "TypeAlias"):
    if hasattr(ast, _name):
        BANNED_NODES[getattr(ast, _name)] = _name.lower()


def lint_source(src, entry, strict=False):
    """Return a list of violation strings. Empty list == passes every documented rule."""
    errs = []
    warns = []

    def E(node, msg):
        errs.append("ERROR line %s: %s" % (getattr(node, "lineno", "?"), msg))

    def W(node, msg):
        warns.append("WARN line %s: %s" % (getattr(node, "lineno", "?"), msg))

    if entry not in ("step", "step_site"):
        errs.append("ERROR entry must be 'step' or 'step_site', got %r" % (entry,))
    nbytes = len(src.encode("utf-8"))
    if nbytes > MAX_SOURCE_BYTES:
        errs.append("ERROR source is %d bytes > %d byte limit" % (nbytes, MAX_SOURCE_BYTES))
    try:
        src.encode("ascii")
    except UnicodeEncodeError:
        warns.append("WARN non-ASCII characters in source (lexer support UNVERIFIED)")
    try:
        tree = ast.parse(src)
    except SyntaxError as ex:
        return errs + ["ERROR line %s: not valid Python: %s" % (ex.lineno, ex.msg)]

    user_funcs = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            if node.name in user_funcs:
                W(node, "function %r defined twice" % node.name)
            user_funcs[node.name] = node

    # --- entry point
    fn = user_funcs.get(entry)
    if fn is None:
        errs.append("ERROR missing required top-level 'def %s(telem, mem):'" % entry)
    else:
        names = [a.arg for a in fn.args.args]
        if names != ["telem", "mem"]:
            E(fn, "entry must be def %s(telem, mem); got (%s)" % (entry, ", ".join(names)))
    other = "step_site" if entry == "step" else "step"
    if other in user_funcs:
        W(user_funcs[other], "also defines %r; wrong entry point for this upload kind?" % other)

    # --- top level: only import math, defs, docstring
    for i, node in enumerate(tree.body):
        if isinstance(node, (ast.Import, ast.FunctionDef)):
            continue
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            if i != 0:
                W(node, "bare string statement at module level")
            continue
        if isinstance(node, ast.Assign):
            W(node, "module-level assignment (module globals are not in the documented grammar; "
                    "'global' is banned, so keep constants inside functions)")
            continue
        if type(node) not in BANNED_NODES:
            E(node, "module-level statement %s not supported (only 'import math' and 'def')" % type(node).__name__)

    assigned_names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            assigned_names.add(node.id)
        elif isinstance(node, ast.arg):
            assigned_names.add(node.arg)

    func_stack_nodes = set()
    for f in ast.walk(tree):
        if isinstance(f, ast.FunctionDef):
            for sub in ast.walk(f):
                if sub is not f and isinstance(sub, ast.FunctionDef):
                    func_stack_nodes.add(sub)

    for node in ast.walk(tree):
        t = type(node)
        if t in BANNED_NODES:
            E(node, "unsupported construct: %s" % BANNED_NODES[t])
            continue

        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name != "math":
                    E(node, "import %s: only 'import math' is supported" % a.name)
                elif a.asname is not None:
                    E(node, "'import math as %s': use plain 'import math'" % a.asname)

        elif isinstance(node, ast.FunctionDef):
            if node.decorator_list:
                E(node, "decorators are not supported")
            a = node.args
            if a.vararg or a.kwarg or a.kwonlyargs or getattr(a, "posonlyargs", []):
                E(node, "def %s: *args/**kwargs/keyword-only/positional-only params not supported" % node.name)
            if a.defaults or [d for d in a.kw_defaults if d is not None]:
                W(node, "def %s: default parameter values are not in the documented grammar" % node.name)
            if node.returns is not None or any(x.annotation is not None for x in a.args):
                W(node, "def %s: type annotations are not in the documented grammar" % node.name)
            if node in func_stack_nodes:
                W(node, "nested def %s (closures not in the documented grammar)" % node.name)
            if node.name in BUILTINS:
                W(node, "def %s shadows a VM builtin" % node.name)

        elif isinstance(node, ast.AnnAssign):
            W(node, "annotated assignment is not in the documented grammar")

        elif isinstance(node, ast.Assign):
            if len(node.targets) > 1:
                W(node, "chained assignment a = b = x is not in the documented grammar")
            for tg in node.targets:
                if isinstance(tg, ast.Attribute):
                    E(node, "attribute assignment is not supported")
                elif isinstance(tg, ast.Subscript) and isinstance(tg.slice, ast.Slice):
                    E(node, "slice assignment is not supported")

        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, OK_AUGOPS):
                E(node, "augmented operator %s= not supported (only += -= *= /=)" % type(node.op).__name__)

        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, OK_BINOPS):
                E(node, "binary operator %s not supported (only + - * / // %% **)" % type(node.op).__name__)

        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                E(node, "bitwise ~ not supported")

        elif isinstance(node, ast.Compare):
            for op in node.ops:
                if isinstance(op, (ast.Is, ast.IsNot)):
                    E(node, "'is' / 'is not' not supported; use == None / != None")
                elif not isinstance(op, OK_CMPOPS):
                    E(node, "comparison operator %s not supported" % type(op).__name__)
            if len(node.ops) > 1:
                W(node, "chained comparison a < b < c is not in the documented grammar; use 'and'")

        elif isinstance(node, (ast.For, ast.While)):
            if node.orelse:
                E(node, "loop 'else' clause is not supported")
            if isinstance(node, ast.For):
                if not isinstance(node.target, ast.Name):
                    E(node, "for-loop target must be a single name")
                it = node.iter
                if isinstance(it, ast.Call) and isinstance(it.func, ast.Name) and it.func.id != "range":
                    W(node, "for iterates over %s(...): only range(...) or a list is documented" % it.func.id)
                if isinstance(it, (ast.Dict, ast.Constant)):
                    W(node, "for iterates over a dict/str literal: only range(...) or a list is documented")

        elif isinstance(node, ast.Call):
            if node.keywords:
                E(node, "keyword arguments in calls are not supported")
            f = node.func
            if isinstance(f, ast.Name):
                if f.id not in BUILTINS and f.id not in user_funcs:
                    E(node, "call to unknown function %s() (not a VM builtin, not defined in this file)" % f.id)
                elif f.id in user_funcs:
                    want = len(user_funcs[f.id].args.args)
                    if len(node.args) != want and not user_funcs[f.id].args.defaults:
                        E(node, "%s() called with %d args, defined with %d" % (f.id, len(node.args), want))
            elif isinstance(f, ast.Attribute):
                if isinstance(f.value, ast.Name) and f.value.id == "math" and "math" not in assigned_names:
                    if f.attr not in MATH_FUNCS:
                        E(node, "math.%s() is not a documented VM builtin" % f.attr)
                    elif f.attr not in MATH_FUNCS_PROVEN:
                        W(node, "math.%s(): documented as bare %s(); math.-prefixed form not yet proven on the stand"
                          % (f.attr, f.attr))
                elif f.attr == "get":
                    if len(node.args) not in (1, 2):
                        E(node, ".get() takes (key) or (key, default)")
                    elif len(node.args) == 1:
                        W(node, "d.get(k) without default (worked in powersat_fdir v4 on the stand; doc shows d.get(k, default))")
                else:
                    W(node, "method call .%s() is not documented (only d.get(k, default)); "
                            "use mem[k] = v / list concatenation instead" % f.attr)
            else:
                E(node, "only direct function calls and d.get() are supported")

        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "math" and "math" not in assigned_names:
                if node.attr not in MATH_CONSTS and node.attr not in MATH_FUNCS:
                    E(node, "math.%s is not available (constants: math.pi, math.e, math.tau)" % node.attr)
            elif node.attr != "get":
                W(node, "attribute access .%s is not in the documented grammar" % node.attr)

        elif isinstance(node, ast.Subscript):
            if isinstance(node.slice, ast.Slice):
                W(node, "slicing a[i:j] is not in the documented grammar")

        elif isinstance(node, ast.Constant):
            v = node.value
            if isinstance(v, (bytes, complex)) or v is Ellipsis:
                E(node, "constant of type %s not supported" % type(v).__name__)

        elif isinstance(node, ast.List):
            if len(node.elts) > MAX_COLLECTION:
                E(node, "list literal has %d items > %d max collection length" % (len(node.elts), MAX_COLLECTION))

        elif isinstance(node, ast.Dict):
            if len(node.keys) > MAX_COLLECTION:
                E(node, "dict literal has %d items > %d max collection length" % (len(node.keys), MAX_COLLECTION))
            if any(k is None for k in node.keys):
                E(node, "dict ** unpacking not supported")

        elif isinstance(node, ast.Name):
            if isinstance(node.ctx, ast.Load) and node.id in (
                    "print", "open", "eval", "exec", "str", "list", "dict", "tuple", "set", "isinstance",
                    "enumerate", "zip", "sorted", "any", "all", "map", "filter", "type", "input", "__import__"):
                if node.id not in assigned_names:
                    E(node, "name %s is not a VM builtin" % node.id)
            if isinstance(node.ctx, ast.Store) and node.id in BUILTINS:
                W(node, "assignment shadows VM builtin %s" % node.id)

    # --- entry point must return a dict on its fall-through path (static sanity only)
    if fn is not None:
        rets = [n for n in ast.walk(fn) if isinstance(n, ast.Return)]
        if not rets:
            E(fn, "%s never returns; it must return a command dict" % entry)
        for r in rets:
            if r.value is None or (isinstance(r.value, ast.Constant) and r.value.value is None):
                W(r, "%s returns None on this path (must return a dict)" % entry)
        last = fn.body[-1] if fn.body else None
        if last is not None and not isinstance(last, (ast.Return, ast.If, ast.While, ast.For)):
            W(last, "%s can fall off the end without a return" % entry)

    # --- crude static recursion check (depth limit 16)
    calls = {}
    for name, f in user_funcs.items():
        calls[name] = set(c.func.id for c in ast.walk(f)
                          if isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id in user_funcs)

    def reaches(a, b, seen):
        for nxt in calls.get(a, ()):
            if nxt == b:
                return True
            if nxt not in seen:
                seen.add(nxt)
                if reaches(nxt, b, seen):
                    return True
        return False

    for name in user_funcs:
        if reaches(name, name, set()):
            warns.append("WARN function %s is recursive (max recursion depth %d)" % (name, MAX_RECURSION))

    errs.sort(key=_line_key)
    warns.sort(key=_line_key)
    return errs + warns if strict else errs


def _line_key(s):
    parts = s.split("line ")
    if len(parts) > 1:
        num = parts[1].split(":")[0]
        if num.isdigit():
            return int(num)
    return 0


def guess_entry(src):
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return "step"
    names = [n.name for n in tree.body if isinstance(n, ast.FunctionDef)]
    return "step_site" if "step_site" in names else "step"


def main(argv):
    strict = "--strict" in argv
    files = [a for a in argv if not a.startswith("--")]
    bad = 0
    for spec in files:
        path, _, entry = spec.partition(":")
        src = open(path).read()
        entry = entry or guess_entry(src)
        out = lint_source(src, entry, strict=strict)
        n_err = len([x for x in out if x.startswith("ERROR")])
        bad += 1 if n_err else 0
        print("%s  entry=%s  bytes=%d/%d  %s" % (path, entry, len(src.encode("utf-8")), MAX_SOURCE_BYTES,
                                               "FAIL (%d errors)" % n_err if n_err else "PASS"))
        for line in out:
            print("   " + line)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
