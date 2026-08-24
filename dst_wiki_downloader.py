from concurrent.futures import ThreadPoolExecutor
import os
import re
import requests

output_dir = "./dst_wiki_data"
os.makedirs(output_dir, exist_ok=True)

base_url = "https://dontstarve.fandom.com/api.php"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


# 简单的维基标记清理函数
def clean_wikitext(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)  # 去注释
    text = re.sub(r"\{\{.*?\}\}", "", text, flags=re.DOTALL)  # 去模板
    text = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", text)  # 还原内链
    text = re.sub(r"==+", "", text)  # 还原标题等号
    return text.strip()


print("1. 正在获取词条标题...")
titles = []
apcontinue = None

while True:
    params = {
        "action": "query",
        "list": "allpages",
        "apnamespace": "0",
        "aplimit": "500",
        "format": "json",
    }
    if apcontinue:
        params["apcontinue"] = apcontinue

    resp = requests.get(
        base_url, headers=headers, params=params, timeout=15
    ).json()
    pages = resp.get("query", {}).get("allpages", [])
    titles.extend([p["title"] for p in pages if "/" not in p["title"]])

    if "continue" in resp:
        apcontinue = resp["continue"]["apcontinue"]
    else:
        break

print(f"成功获取 {len(titles)} 个有效词条，开始下载正文...")

# 分批处理
batch_size = 20
batches = [
    titles[i : i + batch_size] for i in range(0, len(titles), batch_size)
]


def fetch_batch(batch_titles):
    params = {
        "action": "query",
        "prop": "revisions",
        "rvprop": "content",
        "rvslots": "main",
        "titles": "|".join(batch_titles),
        "format": "json",
    }
    saved = 0
    try:
        res = requests.get(
            base_url, headers=headers, params=params, timeout=20
        ).json()
        pages_dict = res.get("query", {}).get("pages", {})

        for _, page in pages_dict.items():
            title = page.get("title", "")
            revisions = page.get("revisions", [])
            if not revisions:
                continue

            # 获取原始正文
            slots = revisions[0].get("slots", {})
            raw_text = slots.get("main", {}).get("*", "")

            # 清理格式
            content = clean_wikitext(raw_text)
            if not content or len(content) < 50:
                continue

            # 安全文件名转换
            safe_title = re.sub(r'[\\/*?:"<>|]', "", title).strip()
            if not safe_title:
                continue

            file_path = os.path.join(output_dir, f"{safe_title}.txt")
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(f"# {title}\n\n{content}")
            saved += 1
    except Exception as err:
        print(f"批次下载报错: {err}")
    return saved


# 开始多线程抓取并实时显示文件写入数
total_saved = 0
with ThreadPoolExecutor(max_workers=6) as executor:
    for count in executor.map(fetch_batch, batches):
        total_saved += count
        if total_saved % 50 == 0 and total_saved > 0:
            print(f"已成功写入 {total_saved} 个文件到本地文件夹...")

print(
    f"全部完成！实际成功保存有效文件数: {len(os.listdir(output_dir))} 个"
)