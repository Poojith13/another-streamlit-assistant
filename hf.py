import config
from huggingface_hub import InferenceClient

Models= getattr(
    config,
    "HF_MODELS",
    ["meta-llama/Llama-3.1-8b-instruct"],
)
def generate_response(prompt: str, temperature: float=0.3, max_tokens: int=512) -> str:
    key=getattr(config, "HF_API_KEY_0014", None)
    if not key:
        return "Error: HF_API_KEY missing in config"
    last_err= None
    for m in Models:
        try:
            c=InferenceClient(model=m, token=key)
            r=c.chat_completion(
                messages=[{"role":"user", "content":prompt}],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return r.choices[0].message.content
        except Exception as e:
            last_err= e
    return(
        "Hugging Face model Failed.\n"            f"Tried models: {Models}"
        "Fix:\n"
        "1) Switch to Groq by importing groq.py in main.py OR\n"
        "2) Replace HF model in hf.py (HF_MODELS).\n"
        f"Details: {type(last_err).__name__}: {last_err}"
        )

