import re
import os
from pathlib import Path
from typing import Optional

PAPER_DIR = Path("papers")
README_PATH = Path("README.md")

# 论文文件名格式: [方向]-[会议/期刊名]-[年份]-[论文名].md
FILENAME_PATTERN = re.compile(
    r"\[([^\]]+)\]-\[([^\]]+)\]-\[(\d{4})\]-\[([^\]]+)\]\.md"
)

# 论文标题行格式（无.md后缀）: [方向]-[会议/期刊名]-[年份]-[论文名]
TITLE_LINE_PATTERN = re.compile(
    r"\[([^\]]+)\]-\[([^\]]+)\]-\[(\d{4})\]-\[([^\]]+)\]"
)


def parse_paper_filename(filename: str) -> Optional[dict]:
    """从文件名解析方向、会议/期刊、年份、论文名

    文件名格式: [方向]-[会议/期刊名]-[年份]-[论文名].md
    如果文件名不匹配格式，会尝试从文件内容第一行解析
    """
    match = FILENAME_PATTERN.match(filename)
    if match:
        direction, venue, year, title = match.groups()
        return {
            "direction": direction,
            "venue": venue,
            "year": year,
            "title": title,
            "filename": filename
        }
    return None


def parse_paper_title_line(content: str) -> Optional[dict]:
    """从文件内容的第一行解析论文元数据

    第一行格式: # [方向]-[会议/期刊名]-[年份]-[论文名]
    跳过开头的空行
    """
    lines = content.strip().split('\n')

    # 找到第一个非空行
    first_line = None
    for line in lines:
        if line.strip():
            first_line = line.strip()
            break

    if first_line is None:
        return None

    # 去掉开头的 # 和可能的空格
    if first_line.startswith('#'):
        first_line = first_line.lstrip('#').strip()

    match = TITLE_LINE_PATTERN.match(first_line)
    if match:
        direction, venue, year, title = match.groups()
        return {
            "direction": direction,
            "venue": venue,
            "year": year,
            "title": title
        }
    return None


def extract_paper_content(paper_path: Path) -> dict:
    """从论文内容提取: 论文下载地址、代码链接、一句话总结内容"""
    result = {
        "paper_url": None,
        "has_code": None,
        "code_url": None,
        "summary": None
    }

    try:
        with open(paper_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"论文文件未找到: {paper_path}")
    except PermissionError:
        raise PermissionError(f"无权限读取论文文件: {paper_path}")
    except Exception as e:
        raise RuntimeError(f"读取论文文件失败 {paper_path}: {e}")

    # 提取论文下载地址
    arxiv_match = re.search(r'\*论文下载地址（可选）：\[([^\]]+)\]\(([^)]+)\)', content)
    if arxiv_match:
        result["paper_url"] = arxiv_match.group(2)

    # 提取代码链接
    code_match = re.search(r'\*代码是否开源：(是|否)\s*\[([^\]]+)\]\(([^)]+)\)', content)
    if code_match:
        result["has_code"] = code_match.group(1)
        result["code_url"] = code_match.group(3)

    # 提取一句话总结内容
    summary_match = re.search(r'## 一句话总结内容\s*>?\s*(.+)', content)
    if summary_match:
        result["summary"] = summary_match.group(1).strip()

    return result


def parse_paper(paper_path: Path) -> Optional[dict]:
    """完整解析论文文件，合并文件名和内容解析结果"""
    filename = paper_path.name
    filename_info = parse_paper_filename(filename)

    try:
        with open(paper_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"论文文件未找到: {paper_path}")
    except PermissionError:
        raise PermissionError(f"无权限读取论文文件: {paper_path}")
    except Exception as e:
        raise RuntimeError(f"读取论文文件失败 {paper_path}: {e}")

    # 如果文件名不匹配格式，尝试从文件内容解析
    if filename_info is None:
        filename_info = parse_paper_title_line(content)

    if filename_info is None:
        return None

    content_info = extract_paper_content(paper_path)

    # Only set filename if not already present in filename_info
    result = {**filename_info, **content_info}
    if "filename" not in filename_info:
        result["filename"] = filename
    return result


def extract_existing_papers_from_readme(readme_path: Path) -> set:
    """从 README.md 表格中提取已存在的论文标题

    匹配表格中的论文链接格式: [[论文名]](papers/xxx.md)
    返回论文标题的集合
    """
    if not readme_path.exists():
        return set()

    with open(readme_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 匹配 [[论文名]](papers/xxx.md) 格式
    pattern = re.compile(r'\[\[([^\]]+)\]\]\(papers/[^\)]+\.md\)')
    matches = pattern.findall(content)
    return set(matches)


def check_duplicate(title: str, existing_titles: set) -> bool:
    """检查论文是否重复

    精确匹配优先（忽略大小写）
    然后检查包含关系（A in B or B in A）
    返回 True 表示重复，False 表示不重复
    """
    title_lower = title.lower()

    # 精确匹配（忽略大小写）
    for existing in existing_titles:
        if title_lower == existing.lower():
            return True

    # 包含关系检查
    for existing in existing_titles:
        existing_lower = existing.lower()
        if title_lower in existing_lower or existing_lower in title_lower:
            return True

    return False


def test_parse_paper():
    paper_path = PAPER_DIR / "CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models.md"
    assert paper_path.exists(), f"测试文件不存在: {paper_path}"
    result = parse_paper(paper_path)
    assert result is not None, "解析结果不应为空"
    assert result["direction"] == "大模型改进搜索算法", f"direction 不匹配: {result.get('direction')}"
    assert result["venue"] == "AAAI", f"venue 不匹配: {result.get('venue')}"
    assert result["year"] == "2026", f"year 不匹配: {result.get('year')}"
    assert "CoEvo" in result["title"], f"title 不包含 CoEvo: {result.get('title')}"
    print(f"解析结果: {result}")


if __name__ == "__main__":
    test_parse_paper()

    # Task 2: 测试查重功能
    def test_duplicate_check():
        existing = {"CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models"}
        assert check_duplicate("CoEvo", existing) == True
        assert check_duplicate("CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models", existing) == True
        assert check_duplicate("Different Paper", existing) == False
        print("查重测试通过")

    test_duplicate_check()