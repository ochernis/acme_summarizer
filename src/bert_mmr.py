from __future__ import annotations
from typing import List, Tuple
import numpy as np

from sentence_transformers import SentenceTransformer
from numpy.linalg import norm

def _cos_sim(a: np.ndarray, b: np.ndarray) -> float:
    denom = (norm(a) * norm(b))
    if denom == 0.0:
        return 0.0
    return float(np.dot(a, b) / denom)

class BERTMMRSummarizer:
    """
    BERT-based sentence embeddings + Maximal Marginal Relevance (MMR) selection.
    This is an UNSUPERVISED extractive baseline that satisfies the 'BERT implementation' requirement.
    """
    def __init__(self, model_name: str = "sentence-transformers/bert-base-nli-mean-tokens", device: str | None = None):
        self.model = SentenceTransformer(model_name, device=device)

    def _embed(self, sentences: List[str]) -> np.ndarray:
        embs = self.model.encode(sentences, show_progress_bar=False, convert_to_numpy=True, normalize_embeddings=True)
        return embs

    def summarize(self, sentences: List[str], max_sentences: int = 3, lambda_mmr: float = 0.65) -> List[Tuple[int, str]]:
        """
        Returns a list of (index, sentence) selected by MMR.
        """
        if len(sentences) == 0:
            return []
        sent_embs = self._embed(sentences)
        doc_emb = np.mean(sent_embs, axis=0)

        selected: List[int] = []
        candidates = list(range(len(sentences)))

        # Greedy MMR
        while len(selected) < min(max_sentences, len(sentences)):
            best_idx = None
            best_score = -1e9
            for i in candidates:
                # relevance to document
                sim_to_doc = _cos_sim(sent_embs[i], doc_emb)
                # redundancy vs already-selected
                sim_to_sel = 0.0
                if selected:
                    sim_to_sel = max(_cos_sim(sent_embs[i], sent_embs[j]) for j in selected)
                score = lambda_mmr * sim_to_doc - (1 - lambda_mmr) * sim_to_sel
                if score > best_score:
                    best_score = score
                    best_idx = i
            selected.append(best_idx)  # type: ignore
            candidates.remove(best_idx)  # type: ignore

        # Preserve original order in output
        selected_sorted = sorted(selected)
        return [(i, sentences[i]) for i in selected_sorted]
