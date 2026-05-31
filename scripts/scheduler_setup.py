"""
スケジューラー設定スクリプト（Mac / Windows 両対応）
使い方: python scheduler_setup.py [setup|remove|status]
"""
import os
import sys
import json
import platform
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent.parent
SCRIPT = Path(__file__).parent / "auto_post.py"
PYTHON = sys.executable


def load_times():
    with open(ROOT / "config" / "schedule.json", encoding="utf-8") as f:
        cfg = json.load(f)
    return cfg.get("times", {"morning": "07:00", "noon": "12:00", "evening": "19:00"})


# ==================== Mac（cron） ====================

def mac_setup():
    times = load_times()
    new_entries = []
    for slot, t in times.items():
        h, m = t.split(":")
        entry = f"{m} {h} * * * {PYTHON} {SCRIPT} {slot} >> {ROOT}/logs/cron.log 2>&1"
        new_entries.append(entry)

    result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    existing = result.stdout if result.returncode == 0 else ""

    # 既存のThreads全自動くんエントリを除去して新規追加
    lines = [l for l in existing.splitlines() if "auto_post.py" not in l]
    lines += new_entries

    new_crontab = "\n".join(lines) + "\n"
    subprocess.run(["crontab", "-"], input=new_crontab, text=True, check=True)

    print("✅ cron登録完了！")
    for slot, t in times.items():
        print(f"   {slot}: 毎日 {t} に自動投稿")


def mac_remove():
    result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    if result.returncode != 0:
        print("登録済みのcronはありません")
        return
    lines = [l for l in result.stdout.splitlines() if "auto_post.py" not in l]
    subprocess.run(["crontab", "-"], input="\n".join(lines) + "\n", text=True)
    print("✅ cronから削除しました")


def mac_status():
    result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    entries = [l for l in result.stdout.splitlines() if "auto_post.py" in l]
    if entries:
        print("✅ 自動投稿 設定済み:")
        for e in entries:
            print(f"   {e}")
    else:
        print("⚠️  自動投稿は設定されていません")


# ==================== Windows（タスクスケジューラー） ====================

TASK_PREFIX = "Threads全自動くん"


def win_setup():
    times = load_times()
    for slot, t in times.items():
        task_name = f"{TASK_PREFIX}_{slot}"
        cmd = [
            "schtasks", "/create", "/f",
            "/tn", task_name,
            "/tr", f'"{PYTHON}" "{SCRIPT}" {slot}',
            "/sc", "daily",
            "/st", t,
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {slot}: 毎日 {t} に自動投稿 登録完了")
        else:
            print(f"❌ {slot} の登録失敗: {result.stderr}")


def win_remove():
    times = load_times()
    for slot in times:
        task_name = f"{TASK_PREFIX}_{slot}"
        result = subprocess.run(
            ["schtasks", "/delete", "/f", "/tn", task_name],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print(f"✅ {task_name}: 削除しました")
        else:
            print(f"⚠️  {task_name}: 見つかりませんでした（すでに削除済みの可能性）")


def win_status():
    times = load_times()
    for slot in times:
        task_name = f"{TASK_PREFIX}_{slot}"
        result = subprocess.run(
            ["schtasks", "/query", "/tn", task_name],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print(f"✅ {task_name}: 設定済み")
        else:
            print(f"⚠️  {task_name}: 未設定")


# ==================== メイン ====================

def main():
    action = sys.argv[1] if len(sys.argv) > 1 else "setup"
    os_name = platform.system()

    print(f"OS: {os_name}  アクション: {action}")
    print("-" * 40)

    if os_name == "Darwin":  # Mac
        if action == "setup":
            mac_setup()
        elif action == "remove":
            mac_remove()
        elif action == "status":
            mac_status()
    elif os_name == "Windows":
        if action == "setup":
            win_setup()
        elif action == "remove":
            win_remove()
        elif action == "status":
            win_status()
    else:
        print(f"⚠️  未対応OS: {os_name}（Mac / Windows のみ対応）")
        sys.exit(1)


if __name__ == "__main__":
    main()
