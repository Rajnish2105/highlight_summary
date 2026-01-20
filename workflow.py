import json
from typing import List, Optional
from dotenv import load_dotenv
from pydantic import BaseModel, Field

# for ai models
from langgraph.graph import START, END, StateGraph
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

# loads the environemnt variables from .env file
load_dotenv(override=True)

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    # model="openai/gpt-oss-20b",
    temperature=0.5,
    model_kwargs={"response_format": {"type": "json_object"}},
)

prompt = PromptTemplate(
    template="""
You are a Professional article editor. Your job is to read the article construct a 60 words summary and 4-5 highlights from the article.

ARTICLE:
{article}

TASK:
- generate a concise summary of the article EXACTLY in 60 words.
- generate the summary in a single paragraph with least 4 sentences.
- generate 3-4 highlights from the article.
- Each highlight should be 10-15 words long.
- Make sure the highlights are very informative and related to article.
- The highlight should explain the entire article.

RULE:
- summary must be exactly 60 words.
- if the highlight or summary includes a special character, make sure to use HTML entities like &amp; for &, &quot; for ", &lt; for <, &gt; for >.
- Provide the response in JSON format as shown below.

IMPORTANT: Respond with valid JSON only, using this exact structure:
{{
    "summary": "...", 
    "highlights": ["...", "...", "...", "..."]
}}
""",
    input_variables=["article"],
)

class GraphState(BaseModel):
    userinput: str = Field(description="The input article text")
    summary: Optional[str] = Field(default=None)
    highlights: Optional[List[str]] = Field(default=None)

# graph nodes
# 1. llm node
async def ainode(state: GraphState):
    try:
        result = await llm.ainvoke(prompt.format(article=state.userinput))
        result = json.loads(result.content)

        # Just return the updates
        return {"summary": result.get("summary", []), "highlights": result.get("highlights", [])}
    except Exception as e:
        print(f"Error in ainode: {e}")
        return {}


builder = StateGraph(GraphState)

# adding the nodes
builder.add_node("ainode", ainode)

# connecting nodes with edges
builder.set_entry_point("ainode")
builder.set_finish_point("ainode")
# builder.add_edge(START, "ainode")
# builder.add_edge("ainode", END)

# building the graph
graph = builder.compile()