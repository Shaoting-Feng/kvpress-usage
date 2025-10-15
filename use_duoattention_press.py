from transformers import pipeline
from kvpress import DuoAttentionPress
import time
import pandas as pd
import csv
import argparse

# Align model naming for both pipeline and (optionally) OpenAI engine
MODEL_NAME = "meta-llama/Meta-Llama-3.1-8B-Instruct"
DEVICE = "cuda:2"

# Initialize the kv-press text-generation pipeline
pipe = pipeline(
    "kv-press-text-generation",
    model=MODEL_NAME,
    device=DEVICE,
    model_kwargs={},
    torch_dtype="bfloat16"
)

def execute_kvpress_request_with_output(row, press) -> tuple[float, float, float, float, str]:
    """
    Execute a single summarisation request using the kv-press pipeline.

    Returns:
        start_time: float   – time when the request started (seconds)
        ttft: float         – time-to-first-token (seconds)
        finish_time: float  – total time taken (seconds)
        throughput: float   – characters per second (approx.)
        generated_text: str – the summary output
    """
    if row.dataset == "repobench-p_e":
        context = (
            f"{row.index_in_dataset}"
            f"TASK: Next-line code prediction (LANG={row.language}).\n"
            "Continue the CURRENT function/method/block in this file.\n"
            "Do NOT start a new function or class.\n\n"
            f"--- Repository context ---\n{row.context}\n\n"
            f"--- File snippet (cursor at end) ---\n{row.input}\n\n"
            "OUTPUT RULES:\n"
            "- Output EXACTLY one line of raw code (no trailing newline).\n"
            "- Preserve leading whitespace/indentation exactly.\n"
            "- Do NOT start a new class/function/interface.\n"
            "- Do NOT output code fences (like ```java, ```python), quotes, comments, or explanations."
        )
    elif row.dataset == "qmsum":
        context = (
            f"{row.index_in_dataset}"
            "You are an expert at query-based multi-domain meeting summarisation.  "
            "Below is the full transcript of the meeting:\n\n"
            f"{row.context}\n\n"
            f"Query: {row.input}\n\n"
            "Please generate a concise, query-focused summary that directly answers the query.  "
            "**Do not include any heading or the word “Summary:” — just output the summary text.**"
        )
    elif row.dataset == "hotpotqa":
        context = (
            f"{row.index_in_dataset}"
            "You are a precise, factual question-answering assistant capable of multi-hop reasoning.  "
            "Below is the supporting context and a question based on that context:\n\n"
            f"{row.context}\n\n"
            f"Question: {row.input}\n\n"
            "Using only the information above, supply the correct answer in no more than five words.  "
            "**Do not include any heading or the word “Answer:” — just output the answer text.**"
        )
    elif row.dataset == "lcc":
        context = (
            f"{row.index_in_dataset}"
            f"TASK: Next-line code prediction (LANG={row.language}).\n"
            "Continue the CURRENT function/method/block in this file.\n"
            "Do NOT start a new function or class.\n\n"
            f"--- Code snippet (cursor at end) ---\n{row.context}\n\n"
            "OUTPUT RULES:\n"
            "- Output EXACTLY one line of raw code (no trailing newline).\n"
            "- Preserve leading whitespace/indentation exactly.\n"
            "- Do NOT start a new class/function/interface.\n"
            "- Do NOT output code fences (like ```java, ```python), quotes, comments, or explanations."
        )
    elif row.dataset == "qasper":
        context = (
            f"{row.index_in_dataset}"
            "You are an expert at answering questions about NLP research papers.  "
            "Below is the full paper content, followed by a question written by an NLP practitioner:\n\n"
            f"{row.context}\n\n"
            f"Question: {row.input}\n\n"
            "Please provide a precise, factual answer based only on the paper.  "
            "**Do not include any heading or the word “Answer:” — just output the answer text.**"
        )
    elif row.dataset == "passage_retrieval_en":
        context = (
            f"{row.index_in_dataset}"
            "You are given 30 English Wikipedia paragraphs and a summary.  "
            "Determine which paragraph number (1–30) the summary corresponds to.  "
            "Output only the index in the format 'Paragraph X'.\n\n"
            f"--- Wikipedia paragraphs ---\n{row.context}\n\n"
            f"--- Summary ---\n{row.input}\n\n"
            "OUTPUT RULES:\n"
            "- Output exactly one line in the format 'Paragraph X'.\n"
            "- Do NOT output the full paragraph text.\n"
            "- Do NOT output explanations or multiple answers."
        )

    result = pipe(context, press=press)

    generated_text = result.get("answer", "")

    return generated_text

def main(input_csv: str, output_csv: str, compression_rate: float):
    # Create DuoAttentionPress with the desired ratio
    press = DuoAttentionPress(head_compression_ratio=compression_rate)

    # Read input rows from CSV (must include columns: index_in_dataset, dataset, context, input)
    df = pd.read_csv(input_csv)
    df['index_in_dataset'] = list(range(len(df)))

    with open(output_csv, "w", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "index_in_dataset",
            "dataset",
            "generated_text"
        ])
        for _, row in df.iterrows():
            text = execute_kvpress_request_with_output(row, press)
            writer.writerow([
                row.index_in_dataset,
                row.dataset,
                text.replace("\n", " ")
            ])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run kv-press summarisation on each row of an input CSV and save results to another CSV"
    )
    parser.add_argument(
        "--input-csv", type=str, default="samsum.csv",
        help="Path to the input CSV file"
    )
    parser.add_argument(
        "--output-csv", type=str, default="results.csv",
        help="Path to the output CSV file"
    )
    parser.add_argument(
        "--compression-rate", type=float, default=0.5,
        help="Compression ratio to use for DuoAttentionPress"
    )
    args = parser.parse_args()
    main(args.input_csv, args.output_csv, args.compression_rate)
