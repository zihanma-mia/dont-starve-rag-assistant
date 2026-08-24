from langchain_community.chat_models import ChatTongyi
from langchain_core.output_parsers import StrOutputParser

from history_stores import HistoryStoreService
from vector_stores import VectorStoreService
import config_data as cfg
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

import os
from dotenv import load_dotenv
load_dotenv()

class RagService:
    def __init__(self):
        self.vector_store = VectorStoreService(DashScopeEmbeddings(model=cfg.embedding_model, dashscope_api_key=os.getenv("DASHSCOPE_API_KEY")))
        self.prompt_template = ChatPromptTemplate.from_messages(
            [
                ("system", "You are a excellent game player, you know everything about the game: Don't starve together"),
                ("system", "According to the references, answer user's questions in a concise way."
                           "Here are the references: {reference}"),
                MessagesPlaceholder(variable_name="history"),
                ("user", "Answer question: {input}"),
            ]
        )
        self.chat_model = ChatTongyi(model=cfg.chat_model, api_key=os.getenv("DASHSCOPE_API_KEY"))
        self.chain = self.__get_chain()

    def __get_chain(self):
        def docs2str(docs):
            if not docs:
                return "None reference"
            ref_text = "["
            for doc in docs:
                ref_text += doc.page_content
            ref_text += "]"
            return ref_text

        retriever = self.vector_store.get_retriever()
        chain = (
                {
                    "input": lambda x: x["input"],
                    "history": lambda x: x.get("history", [])[-6:],
                    "reference": (lambda x: x["input"]) | retriever | docs2str,
                }
                | self.prompt_template
                | self.chat_model
                | StrOutputParser()
        )
        return chain

if __name__ == '__main__':
    rag_service = RagService()
    history_service = HistoryStoreService(db_path="./data/chat_history.db")

    app = history_service.wrap_rag_chain(rag_service.chain)

    session_id = "user_001"

    ans1 = history_service.invoke_with_history(
        app, "What's the last 3 questions I asked?", session_id
    )
    print("AI 1:", ans1)

    # ans2 = history_service.invoke_with_history(
    #     app, "How to get a Volt Goat Horn?", session_id
    # )
    # print("AI 2:", ans2)