# Threads全自動くん

テーマを入力するだけで、Webリサーチ→投稿文生成→Threads自動投稿まで全て行うツールです。

---

## はじめに必ず行うこと

コマンドを実行する前に、`skill/threads-post/SKILL.md` を読み込んで、その指示に従ってください。

---

## コマンド一覧

| コマンド | 動作 |
|---------|------|
| `/post テーマ` | リサーチ→生成→確認→Threads投稿 |
| `/draft テーマ` | 下書き生成のみ（投稿しない） |
| `/setup` | 初期セットアップガイドを表示 |
| `/setup-schedule` | 自動投稿スケジュールを設定 |
| `/stop-schedule` | 自動投稿を停止 |
| `/check` | 環境チェックを実行 |
| `/style` | 発信スタイル設定を確認・編集 |

---

## /setup の動作手順

以下をユーザーに案内してください：

1. **パッケージのインストール**
   `pip install -r requirements.txt` を実行

2. **.env ファイルの作成**
   - Mac: `cp .env.example .env`
   - Windows: `copy .env.example .env`

3. **APIキーの設定**（.envに入力）
   - `THREADS_USER_ID` と `THREADS_ACCESS_TOKEN`（Meta Developer）
   - `TAVILY_API_KEY`（tavily.com で無料取得）
   - `ANTHROPIC_API_KEY`（console.anthropic.com で取得、自動投稿のみ必要）

4. **スタイル設定**
   `config/my_style.md` を開いて自分の発信スタイルを記入

5. **環境チェック**
   `python scripts/check_env.py` を実行して全項目が ✅ か確認
