"""
Webリサーチモジュール
Tavily APIを使ってテーマに関する最新情報を取得する
"""
import os
import sys
import json
import requests
from dotenv import load_dotenv

load_dotenv()


def research(topic: str, max_results: int = 5) -> str:
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        return f"（リサーチスキップ: TAVILY_API_KEYが未設定）\nテーマ: {topic}"

    try:
        response = requests.post(
            "https://api.tavily.com/search",
            json={
                "api_key": api_key,
                "query": topic,
                "search_depth": "basic",
                "max_results": max_results,
                "include_answer": True,
                "language": "ja",
            },
            timeout=15,
        )
        response.raise_for_status()
        data = response.json()

        lines = [f"【リサーチ結果: {topic}】\n"]

        if data.get("answer"):
            lines.append(f"概要: {data['answer']}\n")

        for i, result in enumerate(data.get("results", []), 1):
            title = result.get("title", "")
            content = result.get("content", "")[:250]
            lines.append(f"{i}. {title}\n{content}\n")

        return "\n".join(lines)

    except requests.exceptions.Timeout:
        return f"（リサーチタイムアウト）\nテーマ: {topic}"
    except Exception as e:
        return f"（リサーチエラー: {e}）\nテーマ: {topic}"


if __name__ == "__main__":
    topic = sys.argv[1] if len(sys.argv) > 1 else "副業の始め方"
    result = research(topic)
    print(result)
