import difflib
from typing import Any, Dict, List, Optional
from app.core.base import BaseTool, ToolMetadata
from app.core.registry import tool_registry


@tool_registry.register
class DiffTool(BaseTool):
    metadata = ToolMetadata(
        id="diff",
        name="文本对比",
        description="对比两段文本的差异，高亮显示",
        category="text",
        input_schema={
            "type": "object",
            "properties": {
                "left_text": {
                    "type": "string",
                    "description": "左侧文本"
                },
                "right_text": {
                    "type": "string",
                    "description": "右侧文本"
                }
            },
            "required": ["left_text", "right_text"]
        },
        output_schema={
            "type": "object",
            "properties": {
                "left_lines": {"type": "array"},
                "right_lines": {"type": "array"},
                "stats": {
                    "type": "object",
                    "properties": {
                        "added": {"type": "integer"},
                        "removed": {"type": "integer"},
                        "unchanged": {"type": "integer"}
                    }
                }
            }
        }
    )

    def validate(self, params: Dict[str, Any]) -> Optional[str]:
        if not params.get("left_text"):
            return "左侧文本不能为空"
        if not params.get("right_text"):
            return "右侧文本不能为空"
        return None

    def execute(self, params: Dict[str, Any]) -> Dict[str, Any]:
        left_text = params.get("left_text", "")
        right_text = params.get("right_text", "")

        left_lines = left_text.splitlines(keepends=True)
        right_lines = right_text.splitlines(keepends=True)

        differ = difflib.SequenceMatcher(None, left_lines, right_lines)
        line_opcodes = list(differ.get_opcodes())

        result_left: List[Dict[str, Any]] = []
        result_right: List[Dict[str, Any]] = []
        stats = {"added": 0, "removed": 0, "unchanged": 0}

        # 对齐索引
        li = 0  # left index
        ri = 0  # right index

        for tag, i1, i2, j1, j2 in line_opcodes:
            if tag == "equal":
                stats["unchanged"] += i2 - i1
                for k in range(i1, i2):
                    line = left_lines[k].rstrip('\n\r')
                    result_left.append({"type": "unchanged", "content": line})
                for k in range(j1, j2):
                    line = right_lines[k].rstrip('\n\r')
                    result_right.append({"type": "unchanged", "content": line})
                li = i2
                ri = j2
            elif tag == "delete":
                stats["removed"] += i2 - i1
                for k in range(i1, i2):
                    result_left.append({"type": "removed", "content": left_lines[k].rstrip('\n\r')})
                for k in range(i2 - i1):
                    result_right.append({"type": "placeholder", "content": ""})
                li = i2
            elif tag == "insert":
                stats["added"] += j2 - j1
                for k in range(j2 - j1):
                    result_left.append({"type": "placeholder", "content": ""})
                for k in range(j1, j2):
                    result_right.append({"type": "added", "content": right_lines[k].rstrip('\n\r')})
                ri = j2
            elif tag == "replace":
                stats["removed"] += i2 - i1
                stats["added"] += j2 - j1
                max_lines = max(i2 - i1, j2 - j1)
                for n in range(max_lines):
                    left_line = left_lines[i1 + n].rstrip('\n\r') if i1 + n < i2 else ""
                    right_line = right_lines[j1 + n].rstrip('\n\r') if j1 + n < j2 else ""
                    char_diff = self._char_diff(left_line, right_line)
                    result_left.append({"type": "replaced", "content": char_diff["left"]})
                    result_right.append({"type": "replaced", "content": char_diff["right"]})
                li = i2
                ri = j2

        return {
            "left_lines": result_left,
            "right_lines": result_right,
            "stats": stats
        }

    def _char_diff(self, left: str, right: str) -> Dict[str, List[Dict[str, str]]]:
        """对两行文本进行字符级对比"""
        left_chars: List[Dict[str, str]] = []
        right_chars: List[Dict[str, str]] = []

        matcher = difflib.SequenceMatcher(None, left, right)
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag == "equal":
                for c in left[i1:i2]:
                    left_chars.append({"char": c, "type": "unchanged"})
                for c in right[j1:j2]:
                    right_chars.append({"char": c, "type": "unchanged"})
            elif tag == "replace":
                for c in left[i1:i2]:
                    left_chars.append({"char": c, "type": "removed"})
                for c in right[j1:j2]:
                    right_chars.append({"char": c, "type": "added"})
            elif tag == "delete":
                for c in left[i1:i2]:
                    left_chars.append({"char": c, "type": "removed"})
            elif tag == "insert":
                for c in right[j1:j2]:
                    right_chars.append({"char": c, "type": "added"})

        # 填充短的一边
        max_len = max(len(left_chars), len(right_chars))
        while len(left_chars) < max_len:
            left_chars.append({"char": "", "type": "placeholder"})
        while len(right_chars) < max_len:
            right_chars.append({"char": "", "type": "placeholder"})

        return {"left": left_chars, "right": right_chars}