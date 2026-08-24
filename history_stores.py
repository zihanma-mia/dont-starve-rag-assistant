import os
import sqlite3
from langchain_core.messages import AIMessage, HumanMessage
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import START, MessagesState, StateGraph


class HistoryStoreService:

    def __init__(self, db_path: str = "chat_history.db"):
        self.db_path = db_path
        # 确保目录存在
        os.makedirs(
            os.path.dirname(os.path.abspath(self.db_path)), exist_ok=True
        )
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.checkpointer = SqliteSaver(self.conn)
        self.checkpointer.setup()

    def wrap_rag_chain(self, rag_chain):
        """将外部传入的纯 RAG Chain 包装为具备持久化多轮记忆的 App"""

        def node(state: MessagesState):
            history = state["messages"][:-1]
            latest_input = state["messages"][-1].content

            # 调用外部 RAG Chain
            res_text = rag_chain.invoke(
                {"input": latest_input, "history": history}
            )
            return {"messages": [AIMessage(content=res_text)]}

        builder = StateGraph(state_schema=MessagesState)
        builder.add_node("rag_node", node)
        builder.add_edge(START, "rag_node")

        return builder.compile(checkpointer=self.checkpointer)

    @staticmethod
    def invoke_with_history(app, user_input: str, session_id: str) -> str:
        """统一辅助调用函数"""
        config = {"configurable": {"thread_id": session_id}}
        result = app.invoke(
            {"messages": [HumanMessage(content=user_input)]}, config=config
        )
        return result["messages"][-1].content