# svc_summary/app/router.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from .prompts import SUMMARY_EXPERT_PROMPT

router = APIRouter()

class SummarizeRequest(BaseModel):
    text: str
    max_words: int = 150

@router.post("/summarize")
async def summarize(req: SummarizeRequest):
    try:
        llm = ChatOpenAI(model="gpt-4o", temperature=0.2)
        prompt = SUMMARY_EXPERT_PROMPT.format(max_words=req.max_words)
        response = await llm.ainvoke(prompt + "\n\nText:\n" + req.text)
        return {"summary": response.content.strip()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
