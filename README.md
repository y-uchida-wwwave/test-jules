# Amazon Price Tracker for Notion

指定したAmazon商品の価格を定期的にチェックし、Notionの指定したページに日付と価格を記録するためのPythonスクリプトです。

## 主な機能

-   複数のAmazon商品の価格を追跡できます。
-   商品ごとに記録先のNotionページを指定できます。
-   `config.py` ファイルを編集するだけで、簡単に設定を変更できます。
-   Amazonへの過度なアクセスを防ぐため、リクエスト間に待機時間を設けています。

## セットアップ手順

### 1. リポジトリのクローン

まず、このリポジトリをローカルマシンにクローンします。

### 2. 必要なライブラリのインストール

ターミナル（またはコマンドプロンプト）で、このプロジェクトのディレクトリに移動し、以下のコマンドを実行して必要なライブラリをインストールします。

```bash
pip install -r requirements.txt
```

### 3. `config.py` の設定

`config.py` ファイルを開き、ご自身の情報に合わせて内容を編集します。

#### a. Notion APIキーの設定

1.  **Notionインテグレーションを作成**: [https://www.notion.so/my-integrations](https://www.notion.so/my-integrations) にアクセスし、新しいインテグレーションを作成します。
2.  **APIキーをコピー**: 作成したインテグレーションの「内部インテグレーションシークレット」をコピーします。これがAPIキーです。
3.  **`config.py`に貼り付け**: `NOTION_API_KEY` の値を、コピーしたAPIキーに置き換えます。

    ```python
    # config.py
    NOTION_API_KEY = "secret_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
    ```

#### b. 追跡対象商品とNotionページの設定

1.  **Notionページをインテグレーションに共有**: 価格を記録したいNotionページを開き、右上のメニュー（`...`）から「コネクトの追加」を選び、先ほど作成したインテグレーションを接続します。
2.  **ページIDを取得**: ブラウザでNotionページを開いた際のURLの末尾、32文字の英数字がページIDです。
   (`https://www.notion.so/your-workspace/Page-Title-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` -> `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`)
3.  **`config.py`に商品情報を追加**: `PRODUCTS_TO_TRACK` リストに、追跡したい商品を辞書形式で追加します。

    **設定例:**
    ```python
    # config.py
    PRODUCTS_TO_TRACK = [
        {
            "name": "Anker PowerCore Essential 20000",
            "url": "https://www.amazon.co.jp/dp/B08N52691D",
            "page_id": "1a2b3c4d5e6f7g8h9i0j1k2l3m4n5o6p"
        },
        {
            "name": "ロジクール MX MASTER 3S",
            "url": "https://www.amazon.co.jp/dp/B09V221W4B",
            "page_id": "q1w2e3r4t5y6u7i8o9p0a1s2d3f4g5h6"
        },
    ]
    ```

## 使い方

すべての設定が完了したら、ターミナルで以下のコマンドを実行します。

```bash
python main.py
```

スクリプトが実行され、`config.py`で設定した各商品の価格が取得され、対応するNotionページに追記されます。

## （任意）自動実行

このスクリプトを定期的に実行するには、お使いのOSのスケジューリング機能を利用します。

-   **macOS/Linux**: `cron` を使ってジョブを登録します。
-   **Windows**: `タスクスケジューラ` を使ってタスクを登録します。

これにより、毎日決まった時間に自動で価格をチェック・記録するような運用が可能です。
