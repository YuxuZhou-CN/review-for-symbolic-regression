import re
import os
import argparse
from pathlib import Path
from typing import Optional
import sys

PAPER_DIR = Path("papers")
README_PATH = Path("README.md")

# 论文文件名格式: [方向]-[会议/期刊名]-[年份]-[论文名].md
FILENAME_PATTERN = re.compile(
    r"\[([^\]]+)\]-\[([^\]]+)\]-\[(\d{4})\]-\[([^\]]+)\]\.md"
)

# 论文标题行格式（无.md后缀）: [方向]-[会议/期刊名]-[年份]-[论文名]
# 方向可使用中文竖线（｜）分割多个方向
TITLE_LINE_PATTERN = re.compile(
    r"\[([^\]]+)\]-\[([^\]]+)\]-\[(\d{4})\]-\[([^\]]+)\]"
)


def normalize_directions(direction: Optional[str]) -> list:
    """将方向字段标准化为方向列表。"""
    if not direction:
        return []
    return [item.strip() for item in direction.split("｜") if item.strip()]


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
            "directions": normalize_directions(direction),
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
            "directions": normalize_directions(direction),
            "venue": venue,
            "year": year,
            "title": title
        }
    return None


def extract_paper_content(content: str) -> dict:
    """从论文内容提取: 论文下载地址、代码链接、一句话总结内容"""
    result: dict = {
        "paper_url": None,
        "has_code": None,
        "code_url": None,
        "summary": None
    }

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

    content_info = extract_paper_content(content)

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


def build_table_row(metadata: dict) -> str:
    """构建 Markdown 表格行

    格式: | 年份 | 会议/期刊 | 论文 | 链接 | 摘要 | 代码 |
    """
    year = metadata.get("year", "-")
    venue = metadata.get("venue", "-")
    title = metadata.get("title", "-")
    paper_url = metadata.get("paper_url")
    summary = metadata.get("summary", "-")
    code_url = metadata.get("code_url")

    # 构建论文链接
    filename = metadata.get("filename", "")
    if filename:
        # 转义 title 中的 [ 和 ] 以避免破坏 Markdown 链接格式
        escaped_title = title.replace('[', '\\[').replace(']', '\\]')
        paper_link = f"[[{escaped_title}]](papers/{filename})"
    else:
        paper_link = title

    # 构建链接列
    if paper_url:
        link_cell = f"[论文]({paper_url})"
    else:
        link_cell = "-"

    # 构建代码列
    if code_url:
        code_cell = f"[代码]({code_url})"
    else:
        code_cell = "-"

    return f"| {year} | {venue} | {paper_link} | {link_cell} | {summary} | {code_cell} |"


def insert_paper_into_readme(readme_path: Path, metadata: dict) -> bool:
    """将论文插入到 README.md 对应章节的表格中

    根据 metadata["direction"] 找到对应章节
    在表格分隔符 | --- | 之后插入新行
    返回 True 表示成功

    注意: 此函数非线程安全，并发调用可能导致文件损坏。
    如需并发使用，建议使用文件锁或其他同步机制。
    """
    if not readme_path.exists():
        raise FileNotFoundError(f"README 文件未找到: {readme_path}")

    with open(readme_path, 'r', encoding='utf-8') as f:
        content = f.read()

    directions = metadata.get("directions") or normalize_directions(metadata.get("direction"))
    if not directions:
        raise ValueError("metadata 中缺少 direction 字段")

    separator_pattern = re.compile(r"\| --- \|")
    inserts = []

    for direction in directions:
        section_pattern = re.compile(rf"## {re.escape(direction)}(?:\n|$)")
        section_match = section_pattern.search(content)

        if not section_match:
            raise ValueError(f"未找到对应章节: {direction}")

        section_start = section_match.end()
        separator_match = separator_pattern.search(content, section_start)

        if not separator_match:
            raise ValueError(f"章节 {direction} 中未找到表格分隔符")

        inserts.append((separator_match.end(), direction))

    new_row = "\n" + build_table_row(metadata)
    updated_content = content

    for insert_pos, _direction in sorted(inserts, reverse=True):
        row_text = new_row
        if insert_pos < len(updated_content) and updated_content[insert_pos] != '\n':
            row_text = row_text + "\n"
        updated_content = updated_content[:insert_pos] + row_text + updated_content[insert_pos:]

    with open(readme_path, 'w', encoding='utf-8') as f:
        f.write(updated_content)

    return True


def scan_and_update_all(force: bool = False, check_only: bool = False):
    """扫描 papers/ 目录所有 .md 文件并处理

    对每个文件调用 parse_paper
    查重（除非 force）
    如果 check_only=True，只打印不写入
    返回添加数量和跳过数量
    """
    if not PAPER_DIR.exists():
        print(f"目录不存在: {PAPER_DIR}")
        return -1, 0

    md_files = list(PAPER_DIR.glob("*.md"))
    if not md_files:
        print(f"目录为空: {PAPER_DIR}")
        return 0, 0

    added = 0
    skipped = 0

    for paper_path in md_files:
        try:
            metadata = parse_paper(paper_path)
            if metadata is None:
                print(f"解析失败: {paper_path.name}")
                skipped += 1
                continue

            # 查重（除非 force）
            if not force:
                existing_titles = extract_existing_papers_from_readme(README_PATH)
                if check_duplicate(metadata["title"], existing_titles):
                    print(f"论文已存在，跳过: {metadata['title']}")
                    skipped += 1
                    continue

            if check_only:
                print(f"[CHECK] 会添加: {metadata['title']}")
            else:
                insert_paper_into_readme(README_PATH, metadata)
                print(f"成功插入论文: {metadata['title']}")
                added += 1

        except Exception as e:
            print(f"处理失败 {paper_path.name}: {e}")
            skipped += 1

    print(f"\n汇总: 添加 {added} 篇, 跳过 {skipped} 篇")
    return added, skipped


def update_readme(paper_path: Path, force: bool = False) -> bool:
    """主更新函数

    调用 parse_paper 解析论文
    调用查重功能（如果 not force）
    调用 insert_paper_into_readme 插入
    返回是否成功
    """
    # 解析论文
    metadata = parse_paper(paper_path)
    if metadata is None:
        print(f"解析论文失败: {paper_path}")
        return False

    # 查重（如果 not force）
    if not force:
        existing_titles = extract_existing_papers_from_readme(README_PATH)
        if check_duplicate(metadata["title"], existing_titles):
            print(f"论文已存在，跳过: {metadata['title']}")
            return False

    # 插入到 README
    try:
        insert_paper_into_readme(README_PATH, metadata)
        print(f"成功插入论文: {metadata['title']}")
        return True
    except Exception as e:
        print(f"插入论文失败: {e}")
        return False


def test_parse_paper():
    paper_path = PAPER_DIR / "CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models.md"
    assert paper_path.exists(), f"测试文件不存在: {paper_path}"
    result = parse_paper(paper_path)
    assert result is not None, "解析结果不应为空"
    assert result["direction"] == "大模型改进搜索算法｜大模型增强先验", f"direction 不匹配: {result.get('direction')}"
    assert result["directions"] == ["大模型改进搜索算法", "大模型增强先验"], f"directions 不匹配: {result.get('directions')}"
    assert result["venue"] == "AAAI", f"venue 不匹配: {result.get('venue')}"
    assert result["year"] == "2026", f"year 不匹配: {result.get('year')}"
    assert "CoEvo" in result["title"], f"title 不包含 CoEvo: {result.get('title')}"
    print(f"解析结果: {result}")


def run_tests():
    """运行测试用例"""
    test_parse_paper()

    # Task 2: 测试查重功能
    def test_duplicate_check():
        existing = {"CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models"}
        assert check_duplicate("CoEvo", existing) == True
        assert check_duplicate("CoEvo: Continual Evolution of Symbolic Solutions Using Large Language Models", existing) == True
        assert check_duplicate("Different Paper", existing) == False
        print("查重测试通过")

    test_duplicate_check()


def main():
    parser = argparse.ArgumentParser(description="更新 README.md 论文表格")
    parser.add_argument("--paper", "-p", help="指定单个论文文件路径")
    parser.add_argument("--all", "-a", action="store_true", help="扫描 papers/ 目录处理所有论文")
    parser.add_argument("--force", "-f", action="store_true", help="强制覆盖已存在的论文")
    parser.add_argument("--check", "-c", action="store_true", help="仅检查，不写入")

    args = parser.parse_args()

    if args.paper:
        paper_path = Path(args.paper)
        if not paper_path.exists():
            print(f"错误: 文件不存在 {paper_path}")
            sys.exit(1)
        if not update_readme(paper_path, force=args.force):
            sys.exit(1)
    elif args.all:
        if args.check:
            print("警告: --check 仅在 --all 模式下生效")
            return
        result = scan_and_update_all(force=args.force, check_only=args.check)
        if result == (-1, 0):
            sys.exit(1)
    else:
        if args.check:
            print("错误: --check 需要配合 --all 使用")
            sys.exit(1)
        parser.print_help()


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_tests()
    else:
        main()