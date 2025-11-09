from __future__ import annotations
import argparse
from typing import Dict, List
from .data import load_samsum
from .text_utils import normalize_dialogue, split_sentences
from .bert_mmr import BERTMMRSummarizer
from rouge_score import rouge_scorer
import numpy as np

def rouge_f1(pred: str, ref: str) -> Dict[str, float]:
    scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=True)
    scores = scorer.score(ref, pred)
    return {k: v.fmeasure for k, v in scores.items()}

def main():
    ap = argparse.ArgumentParser(description="Evaluate BERT+MMR extractive baseline on SAMSum.")
    ap.add_argument("--split", type=str, default="validation", choices=["train", "validation", "test"])
    ap.add_argument("--limit", type=int, default=200, help="Number of examples for quick eval")
    ap.add_argument("--max_sentences", type=int, default=3)
    ap.add_argument("--lambda_mmr", type=float, default=0.65)
    ap.add_argument("--model_name", type=str, default="sentence-transformers/bert-base-nli-mean-tokens")
    args = ap.parse_args()

    model = BERTMMRSummarizer(model_name=args.model_name)
    r1_list, r2_list, rl_list = [], [], []

    count = 0
    for ex in load_samsum(split=args.split, limit=args.limit):
        text = normalize_dialogue(ex["dialogue"])
        sentences = split_sentences(text)
        sel = model.summarize(sentences, max_sentences=args.max_sentences, lambda_mmr=args.lambda_mmr)
        pred = " ".join(s for _, s in sel)
        ref = ex["summary"]
        scores = rouge_f1(pred, ref)
        r1_list.append(scores["rouge1"])
        r2_list.append(scores["rouge2"])
        rl_list.append(scores["rougeL"])
        count += 1

    def stats(x: List[float]) -> str:
        return f"{np.mean(x):.4f} ± {np.std(x):.4f}"

    print("ROUGE-1 F1:", stats(r1_list))
    print("ROUGE-2 F1:", stats(r2_list))
    print("ROUGE-L F1:", stats(rl_list))
    print(f"Evaluated {count} examples.")

if __name__ == "__main__":
    main()
