md5_path = "./md5.txt"      # file path to store md5 values

# Chroma
collection_name = "documents"     # collection name of Chroma database
persist_directory = "./dst_chroma_db"   # file path to store Chroma database

# Splitter
chunk_size = 500
chunk_overlap = 50
separators=[
        "\n## ",
        "\n### ",
        "\n\n",
        "\n* ",
        "\n- ",
        "\n",
        ". ",
        " ",
        "",
    ]
min_split_char_num = 500

similarity_threshold = 10

embedding_model = "text-embedding-v4"
chat_model = "qwen3-max"