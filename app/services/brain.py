from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.tools import Tool
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.config import settings
from app.services.inventory_tool import get_inventory_agent
from app.services.vector_tool import get_vector_retriever

def ask_bot(question: str, shop_id: str):
    llm = ChatGoogleGenerativeAI(
        # model="gemini-1.5-flash",
        model="gemini-flash-lite-latest",
        google_api_key=settings.GOOGLE_API_KEY
    )

    # 1. Define Tools
    inventory_agent = get_inventory_agent()
    retriever = get_vector_retriever(shop_id)

    def check_stock(q: str):
        return inventory_agent.invoke(q)['output']

    def search_policy(q: str):
        docs = retriever.invoke(q)
        return "\n".join([d.page_content for d in docs])

    tools = [
        Tool(name="Inventory", func=check_stock, description="Check prices, stock, colors."),
        Tool(name="Policy", func=search_policy, description="Check returns, shipping, rules.")
    ]

    # 2. Define Prompt
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a shop assistant. Use Inventory for products and Policy for rules."),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    # 3. Run Agent
    agent = create_tool_calling_agent(llm, tools, prompt)
    executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
    
    return executor.invoke({"input": question})['output']