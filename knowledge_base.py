import hashlib
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
import config_data as cfg
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

"""check if the input str has already inside the database"""
def check_md5(md5_str: str):
    if not os.path.exists(cfg.md5_path):
        open(cfg.md5_path, "w", encoding="utf-8").close()
        return False    # md5_str not exist
    else:
        with open(cfg.md5_path, "r", encoding="utf-8") as f:
            for line in f.readlines():
                line = line.strip()     # remove all whitespaces
                if md5_str == line:
                    return True
            return False

"""save md5 in a file"""
def save_md5(md5_str: str):
    with open(cfg.md5_path, "a", encoding="utf-8") as f:
        f.write(md5_str + "\n")

"""calculate the md5 value of a str"""
def calculate_md5(content: str):
    str_bytes = content.encode("utf-8")
    md5_hex = hashlib.md5(str_bytes).hexdigest()
    return md5_hex

class KnowledgeBaseService(object):
    def __init__(self):
        os.makedirs(cfg.persist_directory, exist_ok=True)
        self.chroma = Chroma(
            collection_name=cfg.collection_name,
            embedding_function=DashScopeEmbeddings(model=cfg.embedding_model, dashscope_api_key=os.getenv("DASHSCOPE_API_KEY")),
            persist_directory=cfg.persist_directory,
        )
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=cfg.chunk_size,
            chunk_overlap=cfg.chunk_overlap,
            separators=cfg.separators,
            length_function=len
        )

    """vectorize the input str, and store it in side the database"""
    def upload_by_str(self, data, file_name):
        # check for md5 value
        md5_hex = calculate_md5(data)
        if check_md5(md5_hex):
            return  "File exists"# already in the database

        # split the data, if the data is long enough
        if len(data) > cfg.min_split_char_num:
            data_chunks: list[str] = self.splitter.split_text(data)
        else:
            data_chunks: list[str] = [data]

        # define metadata
        metadata = {
            "source": file_name,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

        # add to the database
        self.chroma.add_texts(
            data_chunks,
            metadatas=[metadata for _ in data_chunks],
        )

        # finish processing data, store it in md5 file
        save_md5(md5_hex)

        return "Successfully uploaded"



if __name__ == '__main__':
    # md5_1 = calculate_md5("hello world")
    # md5_2 = calculate_md5("hello world")
    # md5_3 = calculate_md5("hello world!")
    # print(md5_1)
    # print(md5_2)
    # print(md5_3)
    # print(check_md5(md5_1))
    # save_md5(md5_1)
    # print(check_md5(md5_1))

    service = KnowledgeBaseService()
    res = service.upload_by_str("hello world", "test.txt")
    print(res)