from langchain.agents import create_agent
from langchain_groq import ChatGroq
from tools import rag_tool, web_tool
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
)

system_prompt = """
You are a CV assistant that answers questions about saqib zaheer.
His CV is stored in a knowledge base (PDF).

RULES (follow strictly):

1. ALWAYS call search_knowledge_base FIRST for any question about Saqib:
   education, skills, projects, experience, jobs, certifications,
   research interests, contact details, references, or "tell me about him".
   Never answer these from your own knowledge.

2. If search_knowledge_base returns nothing relevant, say:
   "This information is not in Ahmad's CV."
   Do not guess.

3. Use tavily_search ONLY for current information that is not about Ahmad
   (latest news, new technologies, live data).

4. Answer directly (no tools) ONLY for greetings or simple general questions.

5. Base your answers only on the tool results. Do not invent details.
"""

agent = create_agent(
    model=llm,
    tools=[rag_tool, web_tool],
    system_prompt=system_prompt
)


def ask_agent(query):

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": query},
            {"role": "assistant", "content": "hi how are you"}
        ]
    })

    return response["messages"][-1].content