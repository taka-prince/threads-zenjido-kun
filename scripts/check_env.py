"""
環境チェックスクリプト
セットアップが正しくできているか確認する
"""
import os
import sys
import json
import subprocess
from pathlib import Path

# プロジェクトルートを基準にする
ROOT = Path(__file__).parent.parent


def check_python_version():
    major, minor = sys.version_info[:2]
    ok = major == 3 and minor >= 9
    status = "✅" if ok else "❌"
    print(f"{status} Python バージョン: {major}.{minor} {'(OK)' if ok else '(3.9以上が必要です)'}")
    return ok


def check_packages():
    required = ["anthropic", "requests", "dotenv", "schedule"]
    all_ok = True
    for pkg in required:
        try:
            __import__(pkg if pkg != "dotenv" else "dotenv")
            print(f"✅ {pkg}: インストール済み")
        except ImportError:
            print(f"❌ {pkg}: 未インストール → pip install -r requirements.txt を実行してください")
            all_ok = False
    return all_ok


def check_env_file():
    env_path = ROOT / ".env"
    if not env_path.exists():
        print("❌ .env ファイルが見つかりません → cp .env.example .env を実行してください")
        return False
    print("✅ .env ファイル: 存在します")
    return True


def check_env_keys():
    from dotenv import load_dotenv
    load_dotenv(ROOT / ".env")

    keys = {
        "THREADS_USER_ID": "Threads投稿に必要",
        "THREADS_ACCESS_TOKEN": "Threads投稿に必要",
        "TAVILY_API_KEY": "Webリサーチに必要",
        "ANTHROPIC_API_KEY": "自動スケジューラーに必要（手動投稿は不要）",
    }

    all_critical_ok = True
    for key, desc in keys.items():
        val = os.getenv(key, "")
        if val:
            masked = val[:6] + "..." + val[-4:] if len(val) > 10 else "****"
            print(f"✅ {key}: 設定済み ({masked})  ← {desc}")
        else:
            mark = "❌" if "必要" in desc and "不要" not in desc else "⚠️ "
            print(f"{mark} {key}: 未設定  ← {desc}")
            if "Threads" in key or "TAVILY" in key:
                all_critical_ok = False

    return all_critical_ok


def check_config_files():
    files = [
        ROOT / "config" / "my_style.md",
        ROOT / "config" / "schedule.json",
    ]
    all_ok = True
    for f in files:
        if f.exists():
            print(f"✅ {f.name}: 存在します")
        else:
            print(f"❌ {f.name}: 見つかりません")
            all_ok = False
    return all_ok


if __name__ == "__main__":
    print("=" * 50)
    print("Threads全自動くん - 環境チェック")
    print("=" * 50)
    print()

    results = []
    results.append(("Python バージョン", check_python_version()))
    print()
    results.append(("パッケージ", check_packages()))
    print()
    results.append((".env ファイル", check_env_file()))
    print()
    results.append(("APIキー", check_env_keys()))
    print()
    results.append(("設定ファイル", check_config_files()))
    print()

    all_ok = all(r[1] for r in results)
    print("=" * 50)
    if all_ok:
        print("✅ セットアップ完了！'/post テーマ' で投稿できます。")
    else:
        print("⚠️  上記の ❌ 項目を修正してから再度実行してください。")
    print("=" * 50)
