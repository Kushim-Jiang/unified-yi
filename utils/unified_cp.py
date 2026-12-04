"""整理表里的旧码位 → 合并字体 UnifiedYiHeadwords 的新码位。

各整理包 XLSX 的 glyph 列还是原字体的码位（yi.ttf、YiHeadwords-D1D6/U4、YiwenZishiPUA、tyht），
仓库从 2026-12 起统一用合并字体（font/UnifiedYiHeadwords.woff2），book/、rs/ 里存新码位。
对照表在 map/unified_cp.tsv（新码位、来源、类型、原字体、原码位），由
杂项/统一彝文字头字体/build.py 生成。新收的字不在表里时这里会报错：先重建合并字体和对照表。
"""
import csv
from pathlib import Path

_TABLE = Path(__file__).resolve().parent.parent / "map" / "unified_cp.tsv"
_MAP: dict[tuple[str, str, int], str] = {}


def to_unified(source: str, glyph: str, kind: str = "字头") -> str:
    """把来源 `source` 的旧码位字形 `glyph` 换成新码位；占位符「？」和空串原样返回。"""
    if glyph in ("", "？"):
        return glyph
    if not _MAP:
        with _TABLE.open(encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                _MAP[(r["来源"], r["类型"], int(r["原码位"][2:], 16))] = chr(int(r["新码位"][2:], 16))
    key = (source, kind, ord(glyph))
    if key not in _MAP:
        raise KeyError(f"{source} {kind} U+{ord(glyph):04X} 不在 map/unified_cp.tsv：请先重建合并字体和对照表")
    return _MAP[key]
