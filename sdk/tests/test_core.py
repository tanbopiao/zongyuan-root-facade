import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from zongyuan_root.core import bootstrap, LAYERS


def test_full_stack_assembles():
    r = bootstrap({l: "ok" for l in LAYERS})
    assert r["assembled"] and r["order"] == LAYERS


def test_missing_layer_rejected():
    r = bootstrap({"tian": "ok"})
    assert not r["assembled"] and r["missing"] == ["di", "ren", "gui", "shen"]
