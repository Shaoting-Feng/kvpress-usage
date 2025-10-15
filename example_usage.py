from transformers import pipeline
from kvpress import DuoAttentionPress

device = "cuda:0"
model = "meta-llama/Meta-Llama-3.1-8B-Instruct"
model_kwargs = {}
pipe = pipeline("kv-press-text-generation", model=model, device=device, model_kwargs=model_kwargs)

context = "A very long text you want to compress once and for all"
question = "\nA question about the compressed context"  # optional

press = DuoAttentionPress(head_compression_ratio=0.5)
answer = pipe(context, question=question, press=press)["answer"]

print("Answer:", answer)