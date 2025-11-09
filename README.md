# 🧠 Project 3 — Dialogue Summarization (Acme Communications)

### 🔍 Overview  
This project develops an **AI-powered dialogue summarization system** designed for multi-speaker conversations —  
similar to those found on platforms like **Discord**, **Slack**, or **corporate chat applications**.

The system automatically condenses chat logs into concise, informative summaries using **transformer-based models**.  
Two complementary notebooks demonstrate both **production-ready** and **research-grade** pipelines.

---

## 📂 Repository Structure

| File                           | Description                                                                            |
|--------------------------------|----------------------------------------------------------------------------------------|
| `Project3_Final.ipynb`         | Core implementation notebook for production environments — lightweight and deployable. |
| `Project3_Full_Pipeline.ipynb` | Extended research version with full R&D workflow, BERT/BART models, ROUGE evaluation, and ChatGPT comparison. |
| `README.md`                    | Project overview, dependencies, workflow, and references.                              |
| `outputs/`                     | Folder for saved evaluation reports and model outputs (CSV/JSON).                      |

---

## 🧩 Problem Statement

Modern communication tools generate **large volumes of unstructured text**, making it difficult for users  
to follow conversations, retrieve decisions, or identify important updates.  
This project aims to **automatically summarize dialogues** into short, coherent paragraphs or bullet points.

---

## 🏗️ System Architecture

### 1. **Data Source**
- Dataset: [**DialogSum (KnKarthick)**](https://huggingface.co/datasets/knkarthick/dialogsum)  
- Cleaned and tokenized conversation text for model training and evaluation.

### 2. **Extractive Summarization (BERT + MMR)**
- Based on **sentence-transformers/all-MiniLM-L6-v2** embeddings.  
- Selects the most informative sentences using **Maximal Marginal Relevance (MMR)**.  
- Evaluated using **ROUGE-1**, **ROUGE-2**, and **ROUGE-Lsum** metrics.

### 3. **Abstractive Summarization (BART Fine-Tuning)**
- Fine-tuned **BART-base** model using `Seq2SeqTrainer`.  
- Supports GPU and offline CPU modes.  
- Produces coherent human-like summaries beyond surface extraction.

### 4. **Qualitative Comparison (ChatGPT API)**
- Optional block leveraging **GPT-4o-mini** or **GPT-3.5-turbo** for high-level qualitative review.  
- Provides reference summaries and fluency comparison.

### 5. **Evaluation & Error Analysis**
- Quantitative metrics (ROUGE) + human-readable inspection.  
- CSV and JSON export for reproducibility.  
- Error detection via low-scoring samples to improve model fine-tuning.

---

## ⚙️ Technical Stack

| Category      | Tools / Libraries                                |
|---------------|--------------------------------------------------|
| Language      | Python 3.9+                                      |
| Frameworks    | PyTorch, Hugging Face Transformers               |
| Data          | Datasets (`knkarthick/dialogsum`), NumPy, Pandas |
| Metrics       | ROUGE-score                                      |
| Visualization | Matplotlib                                       |
| Deployment    | Jupyter / VS Code compatible                     |
| Optional API  | OpenAI SDK (`gpt-4o-mini`, `gpt-3.5-turbo`)      |

---

## 🧪 Evaluation Summary

| Metric     | Model               | Mean Score (Test Set) |
|------------|---------------------|-----------------------|
| ROUGE-1    | BERT-MMR Extractive |         ~0.28         |
| ROUGE-2    | BERT-MMR Extractive |         ~0.04         |
| ROUGE-Lsum | BERT-MMR Extractive |         ~0.20         |

- BART and ChatGPT versions demonstrated improved **semantic fluency** but required more computational resources.
- Extractive model remained the **most stable** under offline and low-resource constraints.

---

## 🧭 Workflow Summary

1. **Data Preprocessing:** Tokenization and structure check.  
2. **Model Setup:** BERT-based extractive summarizer → BART fine-tuning.  
3. **Training / Evaluation:** ROUGE metrics and qualitative review.  
4. **ChatGPT Integration:** Optional qualitative comparison.  
5. **Error Analysis & Export:** Top-3 low ROUGE samples logged for debugging.  
6. **Final Reporting:** Unified Markdown summary and full-pipeline reproducibility.

---

## 💡 Key Findings

- **Extractive BERT-MMR** ensures factual consistency and clarity.  
- **Abstractive BART** adds linguistic fluidity but may omit minor details.  
- **ChatGPT qualitative mode** achieves human-level readability, serving as a benchmark reference.  
- **Hybrid evaluation** (quantitative + qualitative) gives the most reliable assessment of model quality.

---

## 🧱 Reproducibility

To re-run the notebooks:
```bash
pip install -q transformers datasets rouge-score accelerate sentence-transformers openai

Then execute cells sequentially in:
	•	Project3_Final.ipynb → for baseline demo
	•	Project3_Full_Pipeline.ipynb → for complete research experiment

All experiments are compatible with CPU-only environments and designed for stable offline testing.

⸻

📘 Acknowledgments
	•	Dataset: DialogSum (KnKarthick, Hugging Face)
	•	Libraries: Hugging Face Transformers, PyTorch, ROUGE-score
	•	Supported by: Flatiron School Data Science Program
	•	Research context: Acme Communications — Applied NLP prototype.

⸻

🧾 Citation (Suggested)
Olga Chernis (2025). 
Dialogue Summarization for Multi-Speaker Conversations using BERT, BART, and GPT Models.
Acme Communications | Flatiron School | Research Pipeline Notebook.