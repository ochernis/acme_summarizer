from __future__ import annotations
import argparse
from .text_utils import normalize_dialogue, split_sentences
from .bert_mmr import BERTMMRSummarizer

def main():
    ap = argparse.ArgumentParser(description="Summarize a dialogue using BERT+MMR extractive baseline.")
    ap.add_argument("--input", type=str, required=True, help="Raw dialogue text")
    ap.add_argument("--max_sentences", type=int, default=3, help="Number of sentences in summary")
    ap.add_argument("--lambda_mmr", type=float, default=0.65, help="MMR diversity tradeoff (0-1)")
    ap.add_argument("--model_name", type=str, default="sentence-transformers/bert-base-nli-mean-tokens")
    args = ap.parse_args()

    text = normalize_dialogue(args.input)
    sentences = split_sentences(text)
    model = BERTMMRSummarizer(model_name=args.model_name)
    summary_pairs = model.summarize(sentences, max_sentences=args.max_sentences, lambda_mmr=args.lambda_mmr)

    print("\n=== SUMMARY ===")
    for _, s in summary_pairs:
        print(f"- {s}")

if __name__ == "__main__":
    main()
