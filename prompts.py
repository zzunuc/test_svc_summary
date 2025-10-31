# svc_summary/app/prompts.py
SUMMARY_EXPERT_PROMPT = """
You are a professional summarization expert.  
Given the following text, produce a concise, coherent summary that preserves the main ideas, key facts, and logical flow.  
Do not add information that is not present in the source.  
Limit the summary to {max_words} words.
"""
