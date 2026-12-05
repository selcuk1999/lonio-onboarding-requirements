"""
Safe evaluator for the expression language defined in pipeline/templates/SPEC_FORMAT.md §3.

Only whitelisted syntax is accepted, so requirements stay declarative and every
condition can be executed by the checks (and later by the product).
"""
import ast, datetime, re

ALLOWED = (ast.Expression, ast.BoolOp, ast.And, ast.Or, ast.UnaryOp, ast.Not, ast.Compare,
           ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.In, ast.NotIn, ast.Is, ast.IsNot,
           ast.Name, ast.Load, ast.Constant, ast.Tuple, ast.List, ast.Call, ast.IfExp,
           ast.Dict, ast.Subscript, ast.BinOp, ast.Add, ast.Sub)


def _d(x):
    if x is None:
        return None
    if isinstance(x, datetime.date):
        return x
    return datetime.date.fromisoformat(str(x))


def first_day_of_next_month(x):
    d = _d(x)
    return (d.replace(day=1) + datetime.timedelta(days=32)).replace(day=1).isoformat()


FUNCS = {
    "day": lambda x: _d(x).day,
    "month": lambda x: _d(x).month,
    "year": lambda x: _d(x).year,
    "first_day_of_next_month": first_day_of_next_month,
    "len": lambda x: len(x or []),
    "format_date": lambda x: None if x is None else _d(x).strftime("%d.%m.%Y"),
}


def parse(src: str):
    # true/false/null -> Python, but only outside quoted strings
    parts = re.split(r"('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")", str(src))
    src = "".join(p if i % 2 else re.sub(r"\btrue\b", "True", re.sub(r"\bfalse\b", "False", re.sub(r"\bnull\b", "None", p)))
                  for i, p in enumerate(parts))
    tree = ast.parse(src, mode="eval")
    for node in ast.walk(tree):
        if not isinstance(node, ALLOWED):
            raise ValueError(f"syntax not allowed in expression: {type(node).__name__} in {src!r}")
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in set(FUNCS) | {"asked"}:
                raise ValueError(f"function not allowed: {ast.dump(node.func)} in {src!r}")
    return tree


def names(src: str):
    """Item ids an expression reads (for depends_on checks)."""
    tree = parse(src)
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and node.id not in FUNCS and node.id not in ("asked", "True", "False", "None"):
            out.add(node.id)
        if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "asked":
            for a in node.args:
                if isinstance(a, ast.Name):
                    out.add(a.id)
    return out


def evaluate(src, env: dict, asked: set = frozenset()):
    tree = parse(src)
    funcs = dict(FUNCS, asked=lambda x: x in asked)

    class Names(dict):
        def __missing__(self, k):
            if k in funcs:
                return funcs[k]
            raise NameError(f"unknown name {k!r} in {src!r}")

    # asked(x) receives the *name*, not the value: rewrite asked(x) -> asked('x')
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "asked":
            node.args = [ast.Constant(a.id) if isinstance(a, ast.Name) else a for a in node.args]
    ns = Names(env)
    ns.update(funcs)
    return eval(compile(tree, "<expr>", "eval"), {"__builtins__": {}}, ns)
