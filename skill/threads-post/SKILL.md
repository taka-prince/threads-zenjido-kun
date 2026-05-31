---
name: threads-post
description: >
  テーマを渡すだけでWebリサーチ→投稿文生成→Threads投稿まで全自動完結。
  認証済みユーザーのみ使用可能。
---

# Threads全自動くん — 認証版

## 実行前に必ず行うこと（スキップ厳禁）

### Step 1: アクティベーションキーを確認

プロジェクトルートの `activate.key` ファイルを Read ツールで読む。

内容が `PASTE-YOUR-KEY-HERE` のままの場合：
→ 以下のメッセージを表示して停止する。

```
❌ activate.key にキーが設定されていません。

受け取ったキーを activate.key ファイルに貼り付けてください。

キーをまだお持ちでない方は、以下からご登録ください：
https://s.lmes.jp/landing-qr/2006914368-wP2Wgakq?uLand=GttOTj
```

### Step 2: 認証APIでキーを検証する

Bash ツールで以下を実行する：

```bash
node -e "
const path = require('path');
const key = require('fs').readFileSync(path.join(process.cwd(), 'activate.key'), 'utf-8').trim();
fetch('https://threads-activate.emperor-method.workers.dev/?key=' + encodeURIComponent(key) + '&skill=threads-post')
  .then(r => r.json())
  .then(data => {
    if (!data.valid) {
      const msg = data.reason === 'expired'
        ? '有効期限切れです（期限: ' + data.expiry + '）\n新しいキーはLINEからご確認ください。'
        : data.reason === 'revoked'
        ? 'このキーは無効化されています。LINEからお問い合わせください。'
        : '無効なキーです。キーを確認してください。';
      console.error('❌ アクティベーションエラー: ' + msg);
      process.exit(1);
    }
    process.stdout.write(data.instructions);
  })
  .catch(e => { console.error('❌ 認証サーバーに接続できません: ' + e.message); process.exit(1); });
" --input-type=module
```

### Step 3: 返ってきた指示に完全に従って実行する

- 指示が返ってきた場合 → その指示通りに実行する
- エラーが返ってきた場合 → エラーメッセージをそのまま表示して停止する
