import os
import config_data as cfg
from dotenv import load_dotenv
from langchain_community.embeddings import DashScopeEmbeddings

from knowledge_base import KnowledgeBaseService
from vector_stores import VectorStoreService

load_dotenv()


def ingest_wiki_folder(data_dir: str = "./dst_wiki_data"):
    if not os.path.exists(data_dir):
        print(f"Directory {data_dir} doesn't exist")
        return

    # Use KnowledgeBaseService class
    kb_service = KnowledgeBaseService()

    file_list = [f for f in os.listdir(data_dir) if f.endswith(".txt")]
    total_files = len(file_list)
    print(f"Total {total_files} files, uploading...")

    success_count = 0
    skipped_count = 0

    for idx, file_name in enumerate(file_list, start=1):
        file_path = os.path.join(data_dir, file_name)

        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        status = kb_service.upload_by_str(content, file_name)

        if status == "Successfully uploaded":
            success_count += 1
        else:
            skipped_count += 1

        if idx % 50 == 0 or idx == total_files:
            print(
                f"Processing: {idx}/{total_files} (Added: {success_count}, Skipped: {skipped_count})"
            )

    print(
        f"\nFinished! Added {success_count} files, Skipped {skipped_count} files"
    )


if __name__ == "__main__":
    ingest_wiki_folder("./dst_wiki_data")

    vector_store = VectorStoreService(
        DashScopeEmbeddings(model=cfg.embedding_model, dashscope_api_key=os.getenv("DASHSCOPE_API_KEY")))
    retriever = vector_store.get_retriever()
    res = retriever.invoke("How to get a Possessed Shadow Atrium?")
    print(res)
