# オフィス入館自動化システム

このプロジェクトは、オフィス入館システムの自動予約を行うPythonアプリケーションです。

## 概要

このシステムは以下の機能を提供します：

- 翌日の来客予約を自動的に登録
- ヘッドレスブラウザを使用した自動操作
- Dockerコンテナとしても実行可能

## システム構成

こんな風だったら良いな、というコンポーネント構成ですが、一部しか実装されてません：

![コンポーネント図](screenshot/components.svg)

## 必要条件

- Python 3.x
- Docker（コンテナ実行の場合）
- 以下のPythonパッケージ：
  - playwright==1.55.0
  - hvac==2.3.0

## 環境変数

以下の環境変数を設定する必要があります：

- `VISITOR_USER`: ログインユーザー名
- `VISITOR_PASSWORD`: ログインパスワード

## 使用方法

### Dockerを使用する場合

```bash
docker build -t visitor-check-in .
docker run -e VISITOR_USER="your_username" -e VISITOR_PASSWORD="your_password" visitor-check-in
```

### ローカルで実行する場合

1. 依存関係のインストール：
```bash
pip install -r requirements.txt
playwright install
```

2. スクリプトの実行：
```bash
python main.py
```

## 動作内容

1. 指定されたユーザー認証情報を使用してログイン
2. 翌日の予約を自動的に登録（08:00固定）
3. 予約内容を確認して送信
4. 自動的にログアウト


## 注意事項

- ローカル実行する時は環境変数が設定されていることを確認してください
- 予約時間は08:00に固定されています
- ヘッドレスブラウザモードで動作するため、GUIは表示されません