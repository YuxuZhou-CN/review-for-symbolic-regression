import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Iterable

from catalog import parse_paper, split_note


def translation_parts(path: Path) -> tuple[str, str]:
    """Keep the front matter and official title out of the translation request."""
    text = path.read_text(encoding="utf-8-sig")
    parse_paper(path, text)
    header, body = split_note(text)
    heading, _, prose = body.lstrip().partition("\n")
    return header + "\n" + heading + "\n\n", prose.lstrip()


DEFAULT_MODEL = "deepseek-v4-flash"
DEFAULT_BASE_URL = "https://api.deepseek.com"


SYSTEM_PROMPT = """You are an expert academic translator for AI-for-Science and symbolic regression papers.

Translate the provided Markdown paper note into polished academic English.

Requirements:
- Preserve the original Markdown structure, heading levels, lists, tables, blockquotes, code blocks, formulas, URLs, and image links.
- Translate Chinese prose into natural, precise English.
- Keep paper titles, method names, model names, datasets, mathematical symbols, equations, file paths, URLs, and code identifiers unchanged unless they are clearly written in Chinese.
- Do not add new claims, citations, explanations, or comments.
- Do not omit content.
- Return only the translated Markdown.
"""


def iter_markdown_files(input_dir: Path, single_files: list[Path]) -> list[Path]:
    if single_files:
        return [path for path in single_files if path.suffix.lower() == ".md"]
    return sorted(input_dir.glob("*.md"))


def build_user_prompt(markdown_text: str) -> str:
    return (
        "Translate the following Markdown paper note into English. "
        "Return only the translated Markdown.\n\n"
        "<markdown_to_translate>\n"
        f"{markdown_text}\n"
        "</markdown_to_translate>"
    )


def request_translation(
    *,
    api_key: str,
    base_url: str,
    model: str,
    markdown_text: str,
    temperature: float,
    timeout: int,
    max_tokens: int | None,
    disable_thinking: bool,
) -> str:
    endpoint = base_url.rstrip("/") + "/chat/completions"
    payload: dict = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_user_prompt(markdown_text)},
        ],
        "temperature": temperature,
    }
    if max_tokens is not None:
        payload["max_tokens"] = max_tokens
    if disable_thinking:
        payload["thinking"] = {"type": "disabled"}

    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        endpoint,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )

    with urllib.request.urlopen(request, timeout=timeout) as response:
        response_text = response.read().decode("utf-8")

    data = json.loads(response_text)
    try:
        return data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError(f"Unexpected API response: {response_text[:1000]}") from exc


def translate_with_retries(
    *,
    api_key: str,
    base_url: str,
    model: str,
    markdown_text: str,
    temperature: float,
    timeout: int,
    max_tokens: int | None,
    disable_thinking: bool,
    retries: int,
    retry_sleep: float,
) -> str:
    last_error: Exception | None = None
    for attempt in range(1, retries + 2):
        try:
            return request_translation(
                api_key=api_key,
                base_url=base_url,
                model=model,
                markdown_text=markdown_text,
                temperature=temperature,
                timeout=timeout,
                max_tokens=max_tokens,
                disable_thinking=disable_thinking,
            )
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, RuntimeError) as exc:
            last_error = exc
            if attempt > retries:
                break
            print(f"[retry {attempt}/{retries}] {exc}", file=sys.stderr)
            time.sleep(retry_sleep * attempt)
    raise RuntimeError(f"Translation failed after retries: {last_error}") from last_error


def write_text_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = path.with_suffix(path.suffix + ".tmp")
    temp_path.write_text(text.rstrip() + "\n", encoding="utf-8")
    temp_path.replace(path)


def format_file_list(paths: Iterable[Path]) -> str:
    return "\n".join(f"  - {path}" for path in paths)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Translate paper summary Markdown files into English using DeepSeek."
    )
    parser.add_argument("--input-dir", default="papers", help="Source directory containing Chinese Markdown notes.")
    parser.add_argument("--output-dir", default="papers_en", help="Directory for translated English Markdown notes.")
    parser.add_argument(
        "--paper",
        action="append",
        default=[],
        help="Translate one specific Markdown file. Can be passed multiple times.",
    )
    parser.add_argument("--force", action="store_true", help="Overwrite existing translated files.")
    parser.add_argument("--dry-run", action="store_true", help="Preview files without calling the API.")
    parser.add_argument("--limit", type=int, default=None, help="Translate only the first N files.")
    parser.add_argument("--sleep", type=float, default=0.5, help="Seconds to sleep between API calls.")
    parser.add_argument("--retries", type=int, default=3, help="Retry count for transient API failures.")
    parser.add_argument("--retry-sleep", type=float, default=3.0, help="Base seconds to sleep before retries.")
    parser.add_argument("--timeout", type=int, default=180, help="HTTP request timeout in seconds.")
    parser.add_argument("--temperature", type=float, default=0.1, help="Translation temperature.")
    parser.add_argument("--max-tokens", type=int, default=None, help="Optional max output tokens.")
    parser.add_argument(
        "--model",
        default=os.environ.get("DEEPSEEK_MODEL", DEFAULT_MODEL),
        help="DeepSeek model name. Defaults to DEEPSEEK_MODEL or deepseek-v4-flash.",
    )
    parser.add_argument(
        "--base-url",
        default=os.environ.get("DEEPSEEK_BASE_URL", DEFAULT_BASE_URL),
        help="DeepSeek OpenAI-compatible base URL.",
    )
    parser.add_argument(
        "--api-key-env",
        default="DEEPSEEK_API_KEY",
        help="Environment variable that stores the DeepSeek API key.",
    )
    parser.add_argument(
        "--enable-thinking",
        action="store_true",
        help="Do not send the DeepSeek thinking-disabled flag. Translation usually does not need thinking.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    single_files = [Path(item) for item in args.paper]
    source_files = iter_markdown_files(input_dir, single_files)
    if args.limit is not None:
        source_files = source_files[: args.limit]

    if not source_files:
        print("No Markdown files found.")
        return 0

    planned_outputs: list[tuple[Path, Path]] = []
    for source_path in source_files:
        if not source_path.exists():
            print(f"[missing] {source_path}", file=sys.stderr)
            continue
        target_path = output_dir / source_path.name
        if target_path.exists() and not args.force:
            print(f"[skip exists] {target_path}")
            continue
        if target_path.resolve() == source_path.resolve():
            print("Refusing to overwrite the source note.", file=sys.stderr)
            return 1
        planned_outputs.append((source_path, target_path))

    if args.dry_run:
        for source, _ in planned_outputs:
            translation_parts(source)
        print(f"Model: {args.model}")
        print(f"Base URL: {args.base_url}")
        print(f"Files to translate: {len(planned_outputs)}")
        print(format_file_list(source for source, _ in planned_outputs))
        return 0

    api_key = os.environ.get(args.api_key_env)
    if not api_key:
        print(
            f"Missing API key. Set it in PowerShell first, for example:\n"
            f"  $env:{args.api_key_env}='your_deepseek_api_key'",
            file=sys.stderr,
        )
        return 2

    print(f"Model: {args.model}")
    print(f"Base URL: {args.base_url}")
    print(f"Files to translate: {len(planned_outputs)}")

    translated = 0
    failed = 0
    for index, (source_path, target_path) in enumerate(planned_outputs, start=1):
        print(f"[{index}/{len(planned_outputs)}] {source_path} -> {target_path}")
        try:
            prefix, markdown_text = translation_parts(source_path)
            translated_text = translate_with_retries(
                api_key=api_key,
                base_url=args.base_url,
                model=args.model,
                markdown_text=markdown_text,
                temperature=args.temperature,
                timeout=args.timeout,
                max_tokens=args.max_tokens,
                disable_thinking=not args.enable_thinking,
                retries=args.retries,
                retry_sleep=args.retry_sleep,
            )
            result = prefix + translated_text
            parse_paper(target_path, result)
            write_text_atomic(target_path, result)
            translated += 1
        except Exception as exc:
            failed += 1
            print(f"[failed] {source_path}: {exc}", file=sys.stderr)
        time.sleep(args.sleep)

    print(f"Done. Translated: {translated}. Failed: {failed}. Output: {output_dir.resolve()}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
