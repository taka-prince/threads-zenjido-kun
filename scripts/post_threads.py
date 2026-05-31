"""
Threads投稿モジュール
Meta Graph API を使って Threads に投稿する
"""
import os
import sys
import json
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://graph.threads.net/v1.0"


def create_post(text: str) -> dict:
    """Threadsに投稿する。成功時は {"success": True, "post_id": "..."} を返す"""
    user_id = os.getenv("THREADS_USER_ID")
    token = os.getenv("THREADS_ACCESS_TOKEN")

    if not user_id or not token:
        return {"success": False, "error": "THREADS_USER_ID または THREADS_ACCESS_TOKEN が未設定です"}

    # Step 1: メディアコンテナ作成
    container_url = f"{BASE_URL}/{user_id}/threads"
    container_res = requests.post(
        container_url,
        params={
            "media_type": "TEXT",
            "text": text,
            "access_token": token,
        },
        timeout=15,
    )

    if container_res.status_code != 200:
        return {"success": False, "error": f"コンテナ作成失敗: {container_res.text}"}

    creation_id = container_res.json().get("id")
    if not creation_id:
        return {"success": False, "error": "creation_id が取得できませんでした"}

    # Step 2: 投稿を公開
    publish_url = f"{BASE_URL}/{user_id}/threads_publish"
    publish_res = requests.post(
        publish_url,
        params={
            "creation_id": creation_id,
            "access_token": token,
        },
        timeout=15,
    )

    if publish_res.status_code != 200:
        return {"success": False, "error": f"投稿公開失敗: {publish_res.text}"}

    post_id = publish_res.json().get("id", "")
    return {"success": True, "post_id": post_id}


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("使い方: python post_threads.py '投稿テキスト'")
        sys.exit(1)

    text = sys.argv[1]
    print(f"投稿中...\n{text[:80]}{'...' if len(text) > 80 else ''}")

    result = create_post(text)
    if result["success"]:
        print(f"✅ 投稿成功！ post_id: {result['post_id']}")
    else:
        print(f"❌ 投稿失敗: {result['error']}")
        sys.exit(1)
