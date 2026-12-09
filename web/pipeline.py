"""预渲染聚合管线：values -> 标签。"""

_LABELS = 11
_sum = sum


def prepare(items):
    """预渲染预热入口（探针在计时前调用）。"""
    return None


def process(batch, options=None):
    if not batch:
        return []
    return [{"label": _sum(item["values"]) % _LABELS} for item in batch]


def reset():
    """清空进程内状态：本实现无状态。"""
    return None
