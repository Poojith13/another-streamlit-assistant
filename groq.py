import config
from openai import OpenAI


api_key=config.groq_api_key_0014
GROQ_URL="https://api.groq.com/openai/v1"
Models=getattr(config,"GROQ MODELS", ["openai/gpt-oss-20b"])
def generate_response(prompt: str, temperature: float=.3, max_tokens: int=512) -> str:
    key= getattr(config, 'groq_api_key_0014', None)
    if not key:
        return "Error: groq api key is missing in config.py"
    c= OpenAI(api_key=key, base_url=GROQ_URL)
    last_err= None
    for m in Models:
        try:
            r=c.chat.completions.create(
                model=m,
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return r.choices[0].message.content
        except Exception as e:
            last_err=e
    return (
        "Grox Model failed.\n"
        f"Tried models: {Models}\n"
        "Fix.\n"
        "1)Switch to hf by importing hf.py in main.py OR\n"
        "2)Replace Groq model in groq.py (GROQ_MODELS).\n"
        f"Details: {type(last_err).__name__}: {last_err}"
     )        