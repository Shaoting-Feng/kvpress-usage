# kvpress_run_jsonl.py
# SPDX-License-Identifier: Apache-2.0
"""
Read prompts from a JSONL file (RULER-style), run one kv-press generation per line,
and save a CSV with: index, prediction, ground_truth[, input].

Each JSONL line example:
{
  "index": 1181,
  "input": "<full prompt text>",
  "outputs": ["<gold answer>"]   # optional; may contain multiple candidates
}
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Iterator, Dict, Any, List

import pandas as pd  # not strictly required, but you already had it installed
from transformers import pipeline
from kvpress import KVzipPress


# ====== Config (keep your original defaults; change if you like) ======
MODEL_NAME = "meta-llama/Meta-Llama-3.1-8B-Instruct"


def iter_jsonl(path: str) -> Iterator[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        for ln, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError as je:
                raise RuntimeError(f"Invalid JSON on line {ln}: {je}") from je


def run_once(pipe, prompt: str, press: KVzipPress) -> str:
    # kv-press pipeline returns dict with key "answer"
    result = pipe(prompt, press=press)
    return result.get("answer", "")


def main(input_jsonl: str, output_csv: str, compression_rate: float,
         include_input: bool, gt_joiner: str, device: str):
    # Prepare output dir
    Path(output_csv).parent.mkdir(parents=True, exist_ok=True)

    # Init kv-press
    press = KVzipPress(compression_ratio=compression_rate)
    pipe = pipeline(
        "kv-press-text-generation",
        model=MODEL_NAME,
        device=f"cuda:{device}" if device.isdigit() else device,
        model_kwargs={},
        torch_dtype="bfloat16",
    )

    # CSV columns
    fieldnames: List[str] = ["index", "prediction", "ground_truth"]
    if include_input:
        fieldnames.append("input")

    with open(output_csv, "w", encoding="utf-8", newline="") as fout:
        writer = csv.DictWriter(fout, fieldnames=fieldnames)
        writer.writeheader()

        for row_id, obj in enumerate(iter_jsonl(input_jsonl)):
            prompt = obj.get("input", "")
            if not isinstance(prompt, str) or not prompt:
                # Write an empty row if prompt missing
                writer.writerow({
                    "index": obj.get("index", row_id),
                    "prediction": "",
                    "ground_truth": "",
                    **({"input": ""} if include_input else {}),
                })
                continue

            # Ground truth (join if multiple provided)
            outs = obj.get("outputs", [])
            if isinstance(outs, list):
                ground_truth = gt_joiner.join(map(str, outs))
            else:
                ground_truth = str(outs) if outs is not None else ""

            # Single request
            pred = run_once(pipe, prompt, press).strip()

            row = {
                "index": obj.get("index", row_id),
                "prediction": pred,
                "ground_truth": ground_truth,
            }
            if include_input:
                row["input"] = prompt

            writer.writerow(row)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run kv-press on each JSONL line and save predictions to CSV."
    )
    parser.add_argument("--input-jsonl", type=str, required=True, help="Path to input JSONL file")
    parser.add_argument("--output-csv", type=str, required=True, help="Path to output CSV file")
    parser.add_argument("--compression-rate", type=float, default=0.5,
                        help="Compression ratio for KVzipPress")
    parser.add_argument("--include-input", action="store_true",
                        help="Also include the input prompt text in the CSV")
    parser.add_argument("--gt-joiner", type=str, default=" ||| ",
                        help="Joiner for multiple ground-truths in 'outputs'")
    parser.add_argument("--device", type=str, default="cuda:1",
                        help="Device to run on, e.g., '2' means cuda:2, 'cpu' means CPU")
    args = parser.parse_args()

    main(
        input_jsonl=args.input_jsonl,
        output_csv=args.output_csv,
        compression_rate=args.compression_rate,
        include_input=args.include_input,
        gt_joiner=args.gt_joiner,
        device=args.device,
    )
