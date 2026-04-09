# 🤖 AI Content Engine – LLM-Driven Text Generation & Evaluation
### Status: ✅ Production Ready | 📄 CPU-Optimized | 🧪 Prompt Engineering Framework

This project is a specialized **NLP-driven content generation engine** that utilizes Transformer models (DistilGPT2) to programmatically generate structured text assets. It serves as a technical sandbox for **Prompt Engineering**, content scaling, and LLM output evaluation—core competencies for modern Trust & Safety and Content Operations at Google.

---

## 🎯 Strategic Value (Content Operations Focus)
In a global content environment, manual creation doesn't scale. This project demonstrates:
> "How to utilize Small Language Models (SLMs) to generate high-quality, policy-compliant content variations at scale while maintaining human-in-the-loop oversight."

## 🛠️ Technical Architecture

### **Natural Language Processing**
- **Model:** `distilgpt2` (Small, high-efficiency Transformer via HuggingFace).
- **Inference:** CPU-optimized pipeline for rapid iteration and low-latency generation.
- **Logic:** Custom Python wrappers for parameter tuning (`seed`, `temperature`, `max_length`).

### **Content Management**
- **Automated Versioning:** Systematized output storage in `outputs/` for comparative auditing.
- **Experimentation Suite:** Dedicated scripts to test how slight prompt variations impact content safety and tone.

---

## ✔️ Core Features & Deliverables

### 1. Programmatic Content Generation
* **Dynamic Prompting:** Generates complex storylines, NPC dialogues, and quest logic from minimal user input.
* **Variation Testing:** Uses different `seed` values to produce diverse content outputs, simulating how AI models behave under different user interactions.

### 2. LLM Parameter Experimentation (`experiment.py`)
* **Technical Auditing:** Evaluates how changing `max_length` and `top_k` sampling affects the coherence and quality of the generated text.
* **Human-in-the-Loop Workflow:** Developed a terminal-based "Audit Viewer" (`view_outputs.py`) to quickly review and validate AI-generated assets—mimicking Google’s content moderation tools.

### 3. Workflow Efficiency
* **Resource Mindful:** Designed to run on standard hardware (CPU-only), proving an understanding of cost-effective AI deployment.
* **Modular Structure:** Clean, professional file organization (src/utils/outputs) following software engineering best practices.

---

## 📝 Sample Output Logic
| Input Category | LLM Task | Operational Use Case |
| :--- | :--- | :--- |
| **Creative Content** | Game Lore / NPC Dialogue | Scaling creative assets for interactive platforms. |
| **System Testing** | Prompt Variation Testing | Identifying "Edge Cases" where LLMs might fail or produce low-quality content. |
| **Policy Check** | Quality Evaluation | Auditing generated text for tone, style, and consistency. |

---

## 👨‍💻 Candidate Alignment
This project acts as a bridge between my **MCA background** and the **Google Content Specialist** role:
- **Prompt Engineering:** Demonstrates a deep understanding of how to guide AI models to produce specific, high-quality results.
- **Content Evaluation:** Mirrors the work done during my **AI/ML Internship**, where I validated AI outputs for safety and quality.
- **Technical Literacy:** Proves I can work directly with Transformer models, making me a "Power User" compared to non-technical content applicants.
