"""
自動投稿スクリプト
cron / タスクスケジューラーから呼び出される
使い方: python auto_post.py [morning|noon|evening]
"""
import os
import sys
import json
import datetime
import logging
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(Path(__file__).parent))

from dotenv import load_dotenv
load_dotenv(ROOT / ".env")

from research import research
from post_threads import create_post

# ログ設定
log_file = ROOT / "logs" / f"{datetime.date.today()}.log"
log_file.parent.mkdir(exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)


def load_config():
    with open(ROOT / "config" / "schedule.json", encoding="utf-8") as f:
        return json.load(f)


def load_style():
    style_path = ROOT / "config" / "my_style.md"
    if style_path.exists():
        return style_path.read_text(encoding="utf-8")
    return ""


def get_theme(config: dict, slot: str) -> str:
    """今日の曜日と時間帯スロットからテーマを取得"""
    weekday_map = {
        0: "monday", 1: "tuesday", 2: "wednesday",
        3: "thursday", 4: "friday", 5: "saturday", 6: "sunday"
    }
    today = weekday_map[datetime.date.today().weekday()]
    themes = config.get("weekly_themes", {}).get(today, ["副業", "生産性", "ビジネス思考"])

    slot_index = {"morning": 0, "noon": 1, "evening": 2}.get(slot, 0)
    return themes[slot_index % len(themes)]


def generate_post(theme: str, research_result: str, style: str, config: dict) -> str:
    """Claude APIで投稿文を生成"""
    import anthropic

    min_chars = config.get("post_style", {}).get("min_chars", 150)
    max_chars = config.get("post_style", {}).get("max_chars", 350)
    include_question = config.get("post_style", {}).get("include_question", True)

    style_section = f"\n\n## 発信スタイル\n{style}" if style.strip() else ""

    prompt = f"""以下の情報をもとに、Threadsの投稿文を1つ生成してください。

## テーマ
{theme}

## リサーチ結果
{research_result}
{style_section}

## 投稿のルール
- 文字数: {min_chars}〜{max_chars}字
- 読者が「なるほど」「自分もやってみよう」と思える内容にする
- 1文1行で書き、空行で区切る
- {"最後に読者への問いかけを入れる" if include_question else "問いかけは不要"}
- ハッシュタグは入れない
- 投稿文のみ出力（説明や「投稿文：」などの前置きは不要）
"""

    client = anthropic.Anthropic()
    message = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text.strip()


def run(slot: str):
    logger.info(f"=== 自動投稿開始: {slot} ===")

    config = load_config()
    style = load_style()
    theme = get_theme(config, slot)

    logger.info(f"テーマ: {theme}")

    research_result = research(theme)
    logger.info("リサーチ完了")

    post_text = generate_post(theme, research_result, style, config)
    logger.info(f"生成テキスト ({len(post_text)}字):\n{post_text}")

    result = create_post(post_text)
    if result["success"]:
        logger.info(f"✅ 投稿成功: post_id={result['post_id']}")
    else:
        logger.error(f"❌ 投稿失敗: {result['error']}")
        sys.exit(1)


if __name__ == "__main__":
    slot = sys.argv[1] if len(sys.argv) > 1 else "morning"
    if slot not in ("morning", "noon", "evening"):
        print("使い方: python auto_post.py [morning|noon|evening]")
        sys.exit(1)
    run(slot)
