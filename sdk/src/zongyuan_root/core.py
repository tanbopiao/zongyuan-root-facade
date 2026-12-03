"""元极恒一自治内核：五层装配算子。"""
from __future__ import annotations
from typing import Any, Dict, List

LAYERS = ["tian", "di", "ren", "gui", "shen"]  # 天地人鬼神


def bootstrap(stack: Dict[str, Any]) -> Dict[str, Any]:
    """五层装配：按序校验，缺层即拒装。"""
    missing = [l for l in LAYERS if l not in stack]
    return {"assembled": not missing, "layers": LAYERS, "missing": missing,
            "order": [l for l in LAYERS if l in stack] if not missing else []}


DISPATCH = {"bootstrap": bootstrap}
TOOLS_META = {"bootstrap": {"desc": "五层约束栈装配校验（天地人鬼神）",
    "schema": {"type": "object", "properties": {"stack": {"type": "object"}}, "required": ["stack"]}}}
