"""Strict AST-based math formula evaluator for RES4LYF sigmas/timestep formulas.

Eliminates raw Python eval() while preserving numeric, torch, and numpy math expressions.
"""

from __future__ import annotations

import ast
import math
import operator as _op
from typing import Any, Mapping

import numpy as np
import torch

_MAX_EXPR_LEN = 1024
_MAX_AST_NODES = 256
_MAX_EXPONENT = 1000

_BIN_OPS = {
    ast.Add: _op.add,
    ast.Sub: _op.sub,
    ast.Mult: _op.mul,
    ast.Div: _op.truediv,
    ast.FloorDiv: _op.floordiv,
    ast.Mod: _op.mod,
    ast.Pow: _op.pow,
}

_UNARY_OPS = {
    ast.UAdd: _op.pos,
    ast.USub: _op.neg,
}

_CMP_OPS = {
    ast.Eq: _op.eq,
    ast.NotEq: _op.ne,
    ast.Lt: _op.lt,
    ast.LtE: _op.le,
    ast.Gt: _op.gt,
    ast.GtE: _op.ge,
}

_SAFE_MATH_NAMES = frozenset({
    "abs", "acos", "acosh", "arccos", "arccosh", "arcsin", "arcsinh", "arctan", "arctan2", "arctanh",
    "asin", "asinh", "atan", "atan2", "atanh", "cbrt", "ceil", "clamp", "clip", "cos", "cosh",
    "cumsum", "deg2rad", "degrees", "erf", "erfc", "exp", "exp2", "expm1", "fabs", "flip",
    "floor", "fmod", "frac", "hypot", "isinf", "isnan", "lerp", "linspace", "log", "log10",
    "log1p", "log2", "logspace", "max", "maximum", "mean", "median", "min", "minimum", "nan_to_num",
    "neg", "ones", "ones_like", "pow", "prod", "rad2deg", "radians", "reciprocal", "relu",
    "remainder", "round", "rsqrt", "sigmoid", "sign", "sin", "sinh", "softmax", "sort", "sqrt",
    "square", "std", "sum", "tan", "tanh", "trunc", "var", "where", "zeros", "zeros_like",
    "arange", "full", "full_like", "tensor", "array", "cat", "stack", "concatenate",
})

_SAFE_TENSOR_METHODS = frozenset({
    "abs", "acos", "acosh", "asin", "asinh", "atan", "atanh", "ceil", "clamp", "clamp_min",
    "clamp_max", "clone", "cos", "cosh", "cumsum", "erf", "exp", "exp2", "expm1", "flip",
    "float", "floor", "frac", "int", "item", "log", "log10", "log1p", "log2", "max", "mean",
    "median", "min", "neg", "pow", "prod", "reciprocal", "relu", "reshape", "round", "rsqrt",
    "sigmoid", "sign", "sin", "sinh", "size", "sqrt", "square", "squeeze", "std", "sum", "tan", "tanh",
    "trunc", "unsqueeze", "var", "view", "clip", "astype", "copy", "tolist",
})

_SAFE_CONSTANTS = {
    "pi": math.pi,
    "e": math.e,
    "inf": math.inf,
    "nan": math.nan,
    "True": True,
    "False": False,
    "None": None,
}

_SAFE_BUILTINS = {
    "abs": abs,
    "min": min,
    "max": max,
    "round": round,
    "len": len,
    "sum": sum,
    "int": int,
    "float": float,
    "pow": pow,
}


def _safe_module_attr(mod: Any, name: str) -> Any:
    if name.startswith("_"):
        raise ValueError(f"Disallowed attribute: {name}")
    if name in ("pi", "e", "inf", "nan", "float32", "float64", "int32", "int64"):
        return getattr(mod, name)
    if name in _SAFE_MATH_NAMES and hasattr(mod, name):
        return getattr(mod, name)
    raise ValueError(f"Disallowed attribute on {getattr(mod, '__name__', type(mod).__name__)}: {name}")


def _eval_ast_formula(formula: str, variables: Mapping[str, Any]) -> Any:
    if not isinstance(formula, str):
        raise ValueError("Formula must be a string")
    text = formula.strip()
    if not text:
        raise ValueError("Formula must not be empty")
    if len(text) > _MAX_EXPR_LEN:
        raise ValueError(f"Formula length exceeds limit ({_MAX_EXPR_LEN})")

    tree = ast.parse(text, mode="eval")
    if sum(1 for _ in ast.walk(tree)) > _MAX_AST_NODES:
        raise ValueError(f"Formula complexity exceeds limit ({_MAX_AST_NODES} AST nodes)")

    env = dict(_SAFE_CONSTANTS)
    env.update(variables)

    def _eval(node: ast.AST) -> Any:
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float, bool, type(None))):
                return node.value
            raise ValueError(f"Disallowed literal type: {type(node.value).__name__}")
        if isinstance(node, ast.Name):
            if node.id.startswith("_"):
                raise ValueError(f"Disallowed identifier: {node.id}")
            if node.id in env:
                return env[node.id]
            if node.id == "torch":
                return torch
            if node.id == "np":
                return np
            if node.id == "math":
                return math
            if node.id in _SAFE_MATH_NAMES and hasattr(np, node.id):
                return getattr(np, node.id)
            raise ValueError(f"Unknown or disallowed symbol: {node.id}")
        if isinstance(node, ast.UnaryOp):
            fn = _UNARY_OPS.get(type(node.op))
            if fn is None:
                raise ValueError(f"Disallowed unary operator: {type(node.op).__name__}")
            return fn(_eval(node.operand))
        if isinstance(node, ast.BinOp):
            op_type = type(node.op)
            left = _eval(node.left)
            right = _eval(node.right)
            if op_type is ast.Pow:
                if isinstance(right, (int, float)) and abs(right) > _MAX_EXPONENT:
                    raise ValueError(f"Exponent exceeds safe limit ({_MAX_EXPONENT})")
            fn = _BIN_OPS.get(op_type)
            if fn is None:
                raise ValueError(f"Disallowed binary operator: {op_type.__name__}")
            return fn(left, right)
        if isinstance(node, ast.Compare):
            left = _eval(node.left)
            if len(node.ops) == 1:
                fn = _CMP_OPS.get(type(node.ops[0]))
                if fn is None:
                    raise ValueError(f"Disallowed comparison: {type(node.ops[0]).__name__}")
                return fn(left, _eval(node.comparators[0]))
            acc = None
            for op, comp in zip(node.ops, node.comparators):
                fn = _CMP_OPS.get(type(op))
                if fn is None:
                    raise ValueError(f"Disallowed comparison: {type(op).__name__}")
                right = _eval(comp)
                cond = fn(left, right)
                if acc is None:
                    acc = cond
                elif isinstance(acc, (torch.Tensor, np.ndarray)) or isinstance(cond, (torch.Tensor, np.ndarray)):
                    acc = acc & cond
                else:
                    acc = bool(acc and cond)
                left = right
            return acc
        if isinstance(node, ast.IfExp):
            return _eval(node.body) if _eval(node.test) else _eval(node.orelse)
        if isinstance(node, ast.Tuple):
            return tuple(_eval(e) for e in node.elts)
        if isinstance(node, ast.List):
            return [_eval(e) for e in node.elts]
        if isinstance(node, ast.Subscript):
            target = _eval(node.value)
            if not isinstance(target, (torch.Tensor, np.ndarray, list, tuple)):
                raise ValueError(f"Subscript not allowed on {type(target).__name__}")
            if isinstance(node.slice, ast.Slice):
                sl = slice(
                    _eval(node.slice.lower) if node.slice.lower is not None else None,
                    _eval(node.slice.upper) if node.slice.upper is not None else None,
                    _eval(node.slice.step) if node.slice.step is not None else None,
                )
                return target[sl]
            return target[_eval(node.slice)]
        if isinstance(node, ast.Attribute):
            attr = node.attr
            if attr.startswith("_"):
                raise ValueError(f"Disallowed attribute: {attr}")
            obj = _eval(node.value)
            if obj is torch or obj is np or obj is math:
                return _safe_module_attr(obj, attr)
            if isinstance(obj, (torch.Tensor, np.ndarray)) and attr in ("shape", "ndim", "size", "dtype", "T"):
                return getattr(obj, attr)
            raise ValueError(f"Disallowed attribute access: {type(obj).__name__}.{attr}")
        if isinstance(node, ast.Call):
            args = [_eval(a) for a in node.args]
            kwargs = {}
            for kw in node.keywords:
                if kw.arg is None or kw.arg.startswith("_"):
                    raise ValueError("Disallowed keyword argument")
                if kw.arg not in ("dim", "axis", "keepdim", "keepdims", "min", "max", "decimals", "dtype"):
                    raise ValueError(f"Disallowed keyword argument: {kw.arg}")
                kwargs[kw.arg] = _eval(kw.value)
            if isinstance(node.func, ast.Name):
                fname = node.func.id
                if fname.startswith("_"):
                    raise ValueError(f"Disallowed function: {fname}")
                if fname in _SAFE_BUILTINS:
                    return _SAFE_BUILTINS[fname](*args, **kwargs)
                if fname in _SAFE_MATH_NAMES and hasattr(np, fname):
                    return getattr(np, fname)(*args, **kwargs)
                raise ValueError(f"Disallowed function call: {fname}")
            if isinstance(node.func, ast.Attribute):
                attr = node.func.attr
                if attr.startswith("_"):
                    raise ValueError(f"Disallowed method call: .{attr}")
                obj = _eval(node.func.value)
                if obj is torch or obj is np or obj is math:
                    fn = _safe_module_attr(obj, attr)
                    return fn(*args, **kwargs)
                if isinstance(obj, (torch.Tensor, np.ndarray)) and attr in _SAFE_TENSOR_METHODS:
                    return getattr(obj, attr)(*args, **kwargs)
                raise ValueError(f"Disallowed method call: {type(obj).__name__}.{attr}")
            raise ValueError("Unsupported call target in formula")
        raise ValueError(f"Disallowed formula syntax: {type(node).__name__}")

    return _eval(tree)


def eval_sigma_formula(formula: str, *, a=None, b=None, c=None, x=None, y=None, z=None, s=None) -> Any:
    return _eval_ast_formula(formula, {"a": a, "b": b, "c": c, "x": x, "y": y, "z": z, "s": s})


def compile_timestep_formula(formula: str, var_name: str):
    if var_name not in ("sigma", "t"):
        raise ValueError(f"Unexpected formula variable: {var_name}")
    # Validate syntax eagerly so malformed formulas fail immediately.
    text = str(formula or "").strip()
    if not text or len(text) > _MAX_EXPR_LEN:
        raise ValueError("Invalid timestep/sigma formula length")
    tree = ast.parse(text, mode="eval")
    if sum(1 for _ in ast.walk(tree)) > _MAX_AST_NODES:
        raise ValueError("Timestep/sigma formula exceeds AST complexity limit")

    def _fn(val: Any) -> Any:
        return _eval_ast_formula(text, {var_name: val})

    return _fn
