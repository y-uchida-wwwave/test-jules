# config.py

# 1. Notion APIキーを設定してください
# Notionインテグレーションの「内部インテグレーションシークレット」をコピーして貼り付けます
NOTION_API_KEY = "YOUR_NOTION_API_KEY_HERE"

# 2. 価格を追跡したい商品リストを設定してください
# "name"には商品を識別するための名前を自由につけてください。
# "url"にはAmazonの商品ページのURLを、"page_id"にはNotionページのIDをそれぞれ設定します。
# 例を参考に、必要なだけ商品を追加できます。
PRODUCTS_TO_TRACK = [
    {
        "name": "（例）商品A",
        "url": "https://www.amazon.co.jp/dp/XXXXXXXXXX",
        "page_id": "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
    },
    {
        "name": "（例）商品B",
        "url": "https://www.amazon.co.jp/dp/YYYYYYYYYY",
        "page_id": "yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy"
    },
    # {
    #     "name": "商品名3",
    #     "url": "AmazonのURL",
    #     "page_id": "NotionのページID"
    # },
]
