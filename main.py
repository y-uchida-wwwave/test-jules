import requests
from bs4 import BeautifulSoup
import re
import datetime

def add_price_to_notion(page_id, api_key, price):
    """
    指定されたNotionページに、日付と価格を追記する。
    """
    url = f"https://api.notion.com/v1/blocks/{page_id}/children"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Notion-Version": "2022-06-28",
    }

    today = datetime.date.today().isoformat()
    text_content = f"{today} - ¥{price:,}"

    payload = {
        "children": [
            {
                "object": "block",
                "type": "paragraph",
                "paragraph": {
                    "rich_text": [
                        {
                            "type": "text",
                            "text": {
                                "content": text_content,
                            },
                        }
                    ],
                    "color": "default",
                },
            }
        ]
    }

    try:
        response = requests.patch(url, headers=headers, json=payload, timeout=10)
        response.raise_for_status()
        print(f"Notionページへの書き込み成功: {text_content}")
        return True
    except requests.RequestException as e:
        print(f"Notion APIへのリクエストエラー: {e}")
        if e.response:
            print(f"エラー詳細: {e.response.text}")
        return False


def get_amazon_price(url):
    """
    Amazonの商品ページURLを受け取り、価格を整数で返す。
    価格が取得できない場合はNoneを返す。
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Accept-Language": "ja-JP,ja;q=0.9,en-US;q=0.8,en;q=0.7",
        "Accept-Encoding": "gzip, deflate, br",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
        "Connection": "keep-alive",
        "DNT": "1",
        "Upgrade-Insecure-Requests": "1"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # HTTPエラーがあれば例外を発生させる

        soup = BeautifulSoup(response.content, 'html.parser')

        # 価格要素を複数のセレクタで試す
        # 1. 通常価格やセール価格でよく使われるセレクタ
        price_span = soup.select_one('.a-price.a-text-price .a-offscreen')
        if not price_span:
            # 2. Kindle本などで使われることがあるセレクタ
            price_span = soup.select_one('#kindle-price')
        if not price_span:
            # 3. 新しいレイアウトで使われることがあるセレクタ
             price_span = soup.select_one('span.a-price-whole')


        if price_span:
            price_text = price_span.get_text()
            # "￥", "¥", ",", " " を取り除き、数値のみを抽出
            price = re.sub(r'[￥¥,\s]', '', price_text).strip()
            if price.isdigit():
                return int(price)

        print(f"価格が見つかりませんでした。 URL: {url}")
        return None

    except requests.RequestException as e:
        print(f"リクエストエラーが発生しました: {e}")
        return None
    except Exception as e:
        print(f"予期せぬエラーが発生しました: {e}")
        return None

import config
import time

def main():
    """
    メイン処理。設定ファイルを読み込み、各商品の価格をチェックしてNotionに記録する。
    """
    print("処理を開始します...")

    # APIキーが設定されているかチェック
    if not config.NOTION_API_KEY or config.NOTION_API_KEY == "YOUR_NOTION_API_KEY_HERE":
        print("エラー: config.pyにNotionのAPIキーが設定されていません。")
        return

    if not config.PRODUCTS_TO_TRACK:
        print("情報: config.pyに追跡対象の商品が設定されていません。")
        return

    for product in config.PRODUCTS_TO_TRACK:
        name = product.get("name", "名前未設定")
        url = product.get("url")
        page_id = product.get("page_id")

        print("-" * 30)
        print(f"商品「{name}」の価格をチェック中...")

        if not url or not page_id:
            print(f"エラー: 「{name}」のURLまたはページIDが設定されていません。スキップします。")
            continue

        price = get_amazon_price(url)

        if price is not None:
            print(f"取得価格: ¥{price:,}")
            add_price_to_notion(page_id, config.NOTION_API_KEY, price)
        else:
            print(f"「{name}」の価格取得に失敗しました。")

        # サーバーに負荷をかけすぎないように待機
        print("10秒待機します...")
        time.sleep(10)

    print("-" * 30)
    print("すべての処理が完了しました。")


if __name__ == '__main__':
    main()
