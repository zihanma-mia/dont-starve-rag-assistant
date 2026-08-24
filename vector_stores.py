from langchain_chroma import Chroma
import config_data as cfg


class VectorStoreService:
    def __init__(self, embedding):
        self.embedding = embedding
        self.vector_store = Chroma(
            collection_name=cfg.collection_name,
            embedding_function=self.embedding,
            persist_directory=cfg.persist_directory,
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": cfg.similarity_threshold})

if __name__ == '__main__':
    from langchain_community.embeddings import DashScopeEmbeddings
    import os
    from dotenv import load_dotenv
    load_dotenv()

    vector_store = VectorStoreService(DashScopeEmbeddings(model=cfg.embedding_model, dashscope_api_key=os.getenv("DASHSCOPE_API_KEY")))
    retriever = vector_store.get_retriever()
    res = retriever.invoke("something")
    print(res)