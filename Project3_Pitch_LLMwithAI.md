**Project 3: Language Models for AI Pitch**

***Automated Dialogue Summarization for Acme Communications***

⸻

1. Business Problem and Proposed Solution

Problem Description

Acme Communications, a leading messaging platform, is facing a growing challenge with information overload in its large community and workspace channels. As user bases grow and cross-team communication becomes constant, group discussions produce massive volumes of unstructured text across multiple threads and channels.

Users frequently join conversations after hundreds of new messages and struggle to find the key updates, decisions, and action items. Internal metrics show that:
	•	60 % of users report missing important information after being away just one day.
	•	The average user spends 15–20 minutes daily catching up.
	•	Channels with high message density see a 25 % decline in engagement after a week.

This creates inefficiency and reduces platform satisfaction. Moderators and managers often have to manually summarize conversations, consuming valuable time.

Without an AI summarization tool, Acme risks lower user retention and productivity, and weaker competitive positioning compared to platforms that already integrate intelligent summarization or recap features.

⸻

Solution Vision

Develop an AI-powered conversation summarization feature for Acme Communications, designed to generate concise, structured summaries of lengthy chat threads and discussions.

The proposed system will:
	•	Automatically identify topic boundaries and summarize discussions in key-point format (decisions, questions, outcomes).
	•	Support both on-demand summarization (when a user requests it) and scheduled summaries (e.g., daily recap per channel).
	•	Integrate into the existing Acme chat interface, displaying summaries as pinned recap cards.

Core MVP Features
	•	Context-aware summarization — captures conversational flow and speaker intent.
	•	Structured output — separates decisions, questions, and action items.
	•	Evaluation dashboard — provides ROUGE and human-readability scores for internal QA.

Future Work (Post-MVP)
	•	Interactive summaries — expandable sections for detailed context.
	•	Voice transcription support — integration with voice channels.
	•	Engagement analytics — insights on which topics drive activity.

⸻

Expected Business Impact

Impact Area	KPI / Metric	Target (hypothetical)	Rationale
User Efficiency	Average catch-up time	↓ 40 %	Faster understanding of missed discussions
Engagement	Channel activity rate	↑ 15 %	Reduced information fatigue
Moderator Productivity	Manual summary time	↓ 50 %	Automation of repetitive work
Model Performance	ROUGE-1 ≥ 0.45 / ROUGE-L ≥ 0.40	Quality benchmark vs human summaries	

(Metrics based on internal UX testing benchmarks from similar summarization systems in industry and published SAMSum baselines.)

⸻

2. Problem-Solving Process

7-Step Framework
	1.	Data Exploration & Preparation – Analyze the SAMSum dataset (Gliwa et al., 2019) to understand dialogue structure, clean data, and format for model training.
	2.	Data Assessment (optional augmentation) – Review dataset coverage. Augmentation will only be applied if Acme’s internal chat data differ significantly in tone or structure.
	3.	Model Selection – Implement BERT-based encoder-decoder architecture (e.g., BERTSum) as the baseline model for extractive summarization.
	4.	Fine-Tuning and Optimization – Fine-tune the BERT model using Acme’s internal or simulated chat data, optimizing for ROUGE metrics.
	5.	Evaluation & Testing – Evaluate with ROUGE-1, ROUGE-2, and ROUGE-L; conduct manual review for coherence and readability.
	6.	Prototype Integration – Simulate a prototype interface (Acme Chat UI mockup) showing pinned “AI Recap” summaries per channel.
	7.	Documentation & Reporting – Summarize performance metrics, error analysis, and future improvement recommendations for stakeholders.

⸻

System Flowchart (Updated)

+----------------------------+
|   Raw Chat / Message Data  |
+-------------+--------------+
              |
              v
+-----------------------------+
| Preprocessing & Tokenization|
| (speaker turns, cleanup)    |
+-------------+---------------+
              |
              v
+----------------------------+
|  BERT-based Summarizer     |
|  (fine-tuned extractive)   |
+-------------+--------------+
              |
              v
+----------------------------+
| Postprocessing & Formatting|
| (key-points, length limit) |
+-------------+--------------+
              |
              v
+----------------------------+
| Evaluation (ROUGE + Human) |
+-------------+--------------+
              |
              v
+----------------------------+
| Prototype Summary Display  |
| (Acme Chat Recap Card)     |
+----------------------------+


⸻

Methodology Justification
	•	BERT Extractive Baseline: Encoder-based summarization ensures consistent structure and semantic precision.
	•	Scalability: Fine-tuning a pretrained model minimizes compute cost and accelerates iteration.
	•	Human + Metric Evaluation: Combines objective (ROUGE) and subjective (readability) measures.
	•	Optional Comparison with GPT: ChatGPT (few-shot) may be tested as exploratory comparison, but not as primary deliverable.
	•	Prompt Roles (if used): Explicit speaker tags (“User A:”, “User B:”) improve contextual segmentation.

⸻

3. Timeline and Scope (1-Week Plan)

Day	Phase	Key Tasks	Deliverable
1	Research & Setup	Review summarization methods, explore SAMSum, set up environment	Literature review & setup notes
2	Data Preparation	Clean, tokenize, structure dataset	Processed dataset
3	Baseline Model	Train and test BERT extractive baseline	Initial ROUGE metrics
4	Evaluation	Automate ROUGE scoring and human checks	Evaluation pipeline
5	Optimization	Tune model parameters	Improved metrics
6	Reporting	Summarize findings, document insights	Draft report
7	Presentation	Prepare PDF pitch and slides	Final submission

Risk & Iteration Plan
	•	Dataset Mismatch: Prepare fallback data cleaning scripts.
	•	Compute Constraints: Limit training samples to ≤ 1 k tokens per summary.
	•	Underperforming Model: If ROUGE < 0.4, explore GPT-based comparison for improvement.
	•	Time Management: Allocate final 0.5 day buffer for re-runs and formatting.

⸻

4. Professional Presentation

Deliverable: 3–5 page PDF pitch.
Audience: Acme Communications executive stakeholders (non-technical) + internal ML engineers.

Structure:
	1.	Executive Summary
	2.	Business Problem & Proposed Solution
	3.	Problem-Solving Process (Flowchart)
	4.	Timeline & Risk Management
	5.	Reflection & Future Work

Design Principles:
	•	Clear section hierarchy and white space.
	•	Balanced business and technical tone.
	•	Visuals (flowchart, metric table).
	•	Accessible formatting for print and digital viewing.

⸻

5. Reflection & Next Steps

If successful, Acme could extend this proof-of-concept into:
	•	Voice & meeting recap features (via speech-to-text pipelines).
	•	Topic trend analytics for community insights.
	•	Premium AI workspace tier, offering multilingual summaries and emotion tracking.

This aligns with Acme’s long-term mission to simplify digital communication and enhance collaboration efficiency.

⸻

References
	•	Gliwa et al. (2019) — SAMSum Dataset, EMNLP Proceedings
	•	Liu & Lapata (2019) — Text Summarization with Pretrained Encoders (ACL)
	•	Acme Communications UX Benchmarks, 2025 (internal reference)

⸻

Footer

Project 3 – Language Models for AI Pitch
Flatiron School · Data Science & AI Program · Nov 2025
Prepared by: Olga Chernis
Topic: Automated Dialogue Summarization for Acme Communications