# Threads全自動くん

テーマを入力するだけで、リサーチ→投稿文生成→Threads自動投稿まで全て自動で行うツールです。

**Claude Code（AI）が全て代わりに動かしてくれるので、プログラミングの知識は一切不要です。**

---

## 必要なもの

- [ ] Mac または Windows PC
- [ ] Claude Code（インストール済み）
- [ ] Python 3.9以上
- [ ] 以下の3つのAPIキー（取得方法は下記）

---

## セットアップ手順

### Step 1: Pythonのインストール確認

ターミナル（Mac）またはコマンドプロンプト（Windows）を開いて以下を入力してください。

```
python --version
```

`Python 3.9.x` 以上が表示されればOKです。
表示されない場合は https://www.python.org/downloads/ からインストールしてください。

---

### Step 2: パッケージのインストール

このフォルダをターミナルで開いて、以下を実行してください。

```
pip install -r requirements.txt
```

---

### Step 3: .env ファイルの作成

**Mac の場合：**
```
cp .env.example .env
```

**Windows の場合：**
```
copy .env.example .env
```

作成した `.env` ファイルをテキストエディタで開きます。

---

### Step 4: APIキーの取得・入力

`.env` ファイルに以下の3つを入力します。

#### A. Threads APIキー（Meta Developer）

1. https://developers.facebook.com にアクセス
2. 「マイアプリ」→「アプリを作成」
3. アプリタイプ:「ビジネス」を選択
4. 「Threads API」を追加
5. `THREADS_USER_ID` と `THREADS_ACCESS_TOKEN` を `.env` に入力

> ⚠️ アクセストークンは60日で期限切れになります。期限が来たら再取得してください。

#### B. Tavily APIキー（Webリサーチ用）

1. https://tavily.com にアクセス
2. 無料でアカウント登録（クレジットカード不要）
3. ダッシュボードから APIキーをコピー
4. `TAVILY_API_KEY` に入力

#### C. Anthropic APIキー（自動スケジュール投稿用）

> ※ Claude Codeから手動で投稿する場合は不要です

1. https://console.anthropic.com にアクセス
2. アカウント登録後、「API Keys」からキーを作成
3. `ANTHROPIC_API_KEY` に入力

---

### Step 5: 発信スタイルの設定

`config/my_style.md` をテキストエディタで開いて、自分のプロフィールと発信スタイルを記入してください。

ここに書いた内容をAIが読んで、あなたらしい投稿文を生成します。

---

### Step 6: 環境チェック

全て設定できたら、以下で確認してください。

```
python scripts/check_env.py
```

全項目に ✅ が付いていればセットアップ完了です。

---

## 使い方

このフォルダを **Claude Code** で開いてください。

あとはチャット欄にコマンドを打つだけです。

### 基本コマンド

```
/post 副業の始め方
```
→ リサーチ→投稿文生成→確認→Threads投稿まで全自動

```
/draft 読書習慣の作り方
```
→ 投稿文の下書きだけ生成（投稿はしない）

```
/setup-schedule
```
→ 毎日自動投稿（07:00 / 12:00 / 19:00）の設定

```
/style
```
→ 発信スタイルの設定・確認

```
/check
```
→ 環境チェック

---

## よくある質問

**Q. プログラミングの知識がなくても使えますか？**
A. はい。Claude Codeのチャット欄にコマンドを打つだけで全て動きます。

**Q. 自動投稿の時間を変えたいです**
A. `config/schedule.json` の `times` を編集して、`/setup-schedule` を再実行してください。

**Q. 投稿の内容・テーマを自分でカスタマイズしたいです**
A. `config/my_style.md` と `config/schedule.json` の `weekly_themes` を編集してください。

**Q. エラーが出ました**
A. `logs/` フォルダの最新ログファイルを確認してください。Claude Codeに「このエラーを直して」と貼り付けると解決策を教えてくれます。

**Q. Threadsのトークンが期限切れになりました**
A. Meta Developerで新しいアクセストークンを発行して `.env` を更新してください。

---

## ファイル構成

```
threads-zenjido-kun/
├── CLAUDE.md          ← Claude Code用の設定（触らなくてOK）
├── README.md          ← このファイル
├── .env               ← APIキー（絶対に人に見せない）
├── .env.example       ← APIキーのテンプレ
├── requirements.txt   ← 必要なパッケージ一覧
├── config/
│   ├── my_style.md   ← ★ 自分のスタイルを設定する
│   └── schedule.json ← ★ 投稿時間・テーマを設定する
├── scripts/           ← プログラム本体（触らなくてOK）
└── logs/              ← 投稿ログが自動保存される
```

---

ご不明な点はお気軽にご連絡ください。
