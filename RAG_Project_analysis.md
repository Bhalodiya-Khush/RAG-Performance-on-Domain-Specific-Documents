# Domain-Specific Question Answering: RAG Performance Analysis

## Project brief

**Working title:** Performance Comparison of LLM Question-Answering Approaches Across Medical, Legal, and Technology Domains  
**Document purpose:** Project analysis and research plan  
**Status:** Proposed methodology; experimental results are pending

> This document describes a controlled evaluation plan. It does not report measured performance or make claims that one approach is already superior.

## 1. Executive summary

This project will compare four question-answering systems across medical, legal, and technology domains:

1. A pretrained LLM without retrieval (no-RAG baseline)
2. Basic retrieval-augmented generation (Basic RAG)
3. RAG with query optimization, hybrid retrieval, and reranking (Optimized RAG)
4. Domain-specific adapter fine-tuning, with retrieval enabled for the proposed comparison (Adapter RAG)

The systems will be tested on a shared, held-out question set. The evaluation will report answer correctness, answer relevance, faithfulness where context is supplied, retrieval context precision and recall where retrieval is used, and response time. Results will be broken down by domain and question type. No scores should be entered until experiments have been run.

**Recommended controlled-comparison choice:** Reuse the same adapter-compatible base LLM for all four approaches if feasible, disable adapters for approaches 1–3, and keep the optimized retrieval pipeline fixed for approaches 3–4. This makes the adapter contribution easier to interpret. If different generation models are required, document that the study compares complete systems rather than isolating the effect of fine-tuning.

## 2. Problem statement

Users need answers to questions about uploaded domain documents, but they may also ask general questions that are not answered by those documents. A useful system must therefore support both:

- **Document-grounded questions:** retrieve relevant passages and answer from them, with traceable citations.
- **General domain questions:** when retrieved evidence is absent or insufficient, provide a cautious answer from model knowledge only when reliable, and clearly label that it is not supported by the uploaded documents.

The research problem is to determine how retrieval quality, retrieval enhancements, and domain-specific adapter training affect answer quality and latency across three different domains under comparable test conditions.

## 3. Objectives and research questions

### Objectives

- Implement the four approaches with clearly documented differences.
- Compare them using the same question set, reference answers, and testing environment.
- Measure answer quality, retrieval quality where applicable, and latency.
- Report results separately by domain and by document-grounded versus general questions.
- Identify trade-offs and limitations rather than declaring a universal best model.

### Research questions

- **RQ1:** How does adding document retrieval change answer correctness and relevance compared with a no-RAG baseline?
- **RQ2:** Do query optimization, hybrid search, and reranking improve retrieval and answer metrics over Basic RAG?
- **RQ3:** With the retrieval pipeline held constant, how does domain-specific adapter fine-tuning affect answer quality and latency?
- **RQ4:** Do the results differ between medical, legal, and technology questions, or between document-grounded and general questions?

These are questions to test, not expected outcomes.

## 4. Scope and assumptions

### In scope

- Three document domains: Medical, Legal, and Technology.
- User document upload, text extraction, chunking, domain-specific indexing, question answering, and evaluation.
- Both document-grounded and general domain-related questions.
- Offline evaluation using a held-out dataset and reference answers.

### Proposed assumptions to confirm during implementation

- The fourth approach includes retrieval (Adapter RAG), as in the supplied architecture specification.
- For a controlled comparison of approaches 3 and 4, both use the same optimized retrieval pipeline; the main difference is whether a domain adapter is active.
- The same base generation model is used across approaches when technically and operationally feasible.
- Documents and evaluation data are authorized for the intended use and are handled according to applicable privacy, licensing, and institutional requirements.

If these assumptions change, record the change and its effect on comparability before running the final evaluation.

## 5. System overview

### Domain and question handling

1. A user uploads documents and/or submits a question.
2. Uploaded content is extracted, assigned to a domain, chunked, embedded, and stored in the matching collection.
3. A question is classified as Medical, Legal, or Technology. Domain identification selects the relevant collection or adapter; it is not itself retrieval.
4. The selected approach either answers directly with an LLM or retrieves evidence and generates an answer.
5. Retrieval-enabled approaches check whether the available context is relevant and sufficient.
6. The answer identifies document-supported claims and citations separately from any general model knowledge.
7. Responses, contexts, and latency are recorded for evaluation.

### Hybrid question-answering policy

- When relevant context is sufficient, answer from that context and cite the source document and passage.
- When context is missing or insufficient, do not imply that the answer came from uploaded documents. Either provide a clearly labeled general answer when reliable or state that evidence is insufficient.
- For medical and legal topics, communicate uncertainty and avoid presenting the system as a substitute for qualified professional advice.
- The no-RAG baseline does not retrieve documents; its answers must not be presented as document-grounded.

## 6. Approaches under comparison

| Capability         | 1. No-RAG                                       | 2. Basic RAG                       | 3. Optimized RAG                      | 4. Adapter RAG                                       |
| ------------------ | ----------------------------------------------- | ---------------------------------- | ------------------------------------- | ---------------------------------------------------- |
| Generation model   | Shared pretrained LLM                           | Same predefined LLM where feasible | Same predefined LLM where feasible    | Shared adapter-compatible base LLM                   |
| Document retrieval | No                                              | Semantic vector search             | Semantic + keyword search             | Proposed: same optimized retrieval as approach 3     |
| Domain handling    | Domain label for analysis; no collection lookup | Select domain-specific collection  | Select domain-specific collection     | Select domain-specific collection and domain adapter |
| Query optimization | No                                              | No                                 | Yes                                   | Same as approach 3, if retrieval is included         |
| Reranking          | No                                              | No                                 | Yes                                   | Same as approach 3, if retrieval is included         |
| Fine-tuning        | No                                              | No                                 | No                                    | Separate parameter-efficient adapter per domain      |
| Adapter usage      | None                                            | None                               | None                                  | Activate only the selected domain adapter            |
| Answer basis       | Pretrained model knowledge                      | Retrieved context plus model       | Selected retrieved context plus model | Selected context plus base model and domain adapter  |

### Approach 1 — LLM without RAG

**Flow:** User question → pretrained LLM → generated answer

This is the direct-generation baseline. No document collection, retrieval, or context is used. It provides a point of comparison for the effect of adding retrieval.

### Approach 2 — Basic RAG

**Indexing:** Upload → text extraction → chunking → embeddings → domain-specific vector collection  
**Inference:** Question → domain identification → semantic retrieval → top-k chunks → LLM with question and context → answer

Use the same generation LLM as approach 1 wherever possible. Record retrieved passages so answer faithfulness and retrieval metrics can be evaluated.

### Approach 3 — Optimized RAG

**Inference:** Question → domain identification → query optimization → semantic and keyword retrieval → merge results → rerank → select context → LLM → answer

Keep the generation model consistent with approach 2 wherever possible. Record query rewrites, retrieval results, reranker scores, selected context, and latency by pipeline stage where practical.

### Approach 4 — Domain-specific adapter RAG

Use one adapter-compatible pretrained base LLM and train three independent adapters:

- Medical dataset → Medical adapter
- Legal dataset → Legal adapter
- Technology dataset → Technology adapter

At inference, identify the domain, select one adapter, retrieve relevant context if using the proposed Adapter RAG design, and generate an answer with the shared base model and selected adapter. Keep adapter training separate from document embedding and retrieval: uploaded document embeddings are not automatically adapter-training data. For LoRA-style training, document which base parameters are frozen and which adapter parameters are trainable.

**Fair-comparison recommendation:** Reuse approach 3's retrieval configuration for approach 4. This helps isolate the adapter's contribution. If the fine-tuned system uses a different retrieval pipeline or base model, disclose those differences and interpret the comparison as system-level, not adapter-only.

## 7. Architecture diagrams

The diagrams below are editable Mermaid source. Render them in a Markdown viewer or export workflow that supports Mermaid.

### 7.1 Overall system

```mermaid
flowchart TD
    U[User] --> D[Document upload]
    U --> Q[Question input]
    D --> E[Extract text and assign document domain]
    E --> C[Chunking and embeddings]
    C --> V[(Vector database)]
    V --> VM[Medical collection]
    V --> VL[Legal collection]
    V --> VT[Technology collection]
    Q --> DI[Identify question domain and type]
    DI --> N[1. No-RAG LLM]
    DI --> B[2. Basic RAG]
    DI --> O[3. Optimized RAG]
    DI --> F[4. Adapter RAG]
    VM --> B
    VL --> B
    VT --> B
    VM --> O
    VL --> O
    VT --> O
    VM --> F
    VL --> F
    VT --> F
    N --> A[Generated answers]
    B --> A
    O --> A
    F --> A
    A --> P[Evaluation and comparison]
```

### 7.2 Basic RAG

```mermaid
flowchart TD
    D[Uploaded document] --> E[Text extraction]
    E --> C[Chunking]
    C --> EM[Embedding model]
    EM --> V[(Domain-specific vector collections)]
    Q[User question] --> DI[Domain identification]
    DI --> S[Question embedding and semantic search]
    V --> S
    S --> K[Top-k relevant chunks]
    Q --> P[Question plus retrieved context]
    K --> P
    P --> L[Shared pretrained LLM]
    L --> A[Generated answer with citations]
```

### 7.3 Optimized RAG

```mermaid
flowchart TD
    Q[User question] --> D[Domain identification]
    D --> O[Query optimization]
    O --> S[Semantic search]
    O --> K[Keyword search]
    V[(Selected domain collection and keyword index)] --> S
    V --> K
    S --> M[Merge retrieval results]
    K --> M
    M --> R[Reranking]
    R --> C[Context selection]
    Q --> P[Original question plus selected context]
    C --> P
    P --> L[Shared pretrained LLM]
    L --> A[Generated answer with citations]
```

### 7.4 Adapter training and inference

```mermaid
flowchart TD
    B[One adapter-compatible base LLM] --> M[Train Medical adapter]
    B --> L[Train Legal adapter]
    B --> T[Train Technology adapter]
    MD[Medical training data] --> M
    LD[Legal training data] --> L
    TD[Technology training data] --> T
    M --> MA[Medical adapter]
    L --> LA[Legal adapter]
    T --> TA[Technology adapter]
    Q[User question] --> D[Domain identification]
    D --> S{Select one adapter}
    S --> MA
    S --> LA
    S --> TA
    D --> R[Optimized domain retrieval]
    V[(Domain document collections)] --> R
    R --> C[Relevant context]
    Q --> P[Question plus context]
    C --> P
    P --> G[Base LLM with selected adapter]
    G --> A[Generated answer with citations]
```

## 8. Model and component selection

### Generation model

Select one generation model for approaches 1–3 and keep it fixed where possible. Record the provider/model identifier, version, decoding parameters, prompt template, and date of access. If approach 4 uses a different base model, disclose this as a confounding factor.

### Adapter base model

Select one model that explicitly supports the chosen parameter-efficient fine-tuning method and is feasible under the project's hardware, license, and data-governance constraints. Llama, Qwen, and Mistral are candidate model families, not a claim that every model in those families is interchangeable or adapter-compatible. Record the exact model/version and adapter configuration.

### Retrieval components

Document and fix the embedding model, chunking strategy, vector store, keyword index, reranker, top-k settings, and query optimization method. Avoid changing these between approaches 3 and 4 if the goal is to isolate adapter effects.

## 9. Dataset and experimental protocol

### Dataset design

Build a held-out evaluation set that covers:

- Each domain: Medical, Legal, Technology.
- Document-grounded questions answerable from the supplied corpus.
- General domain questions not explicitly answered by the uploaded corpus.
- Questions with insufficient, conflicting, or ambiguous evidence, where appropriate.

For each evaluation item, store a stable ID, domain, question type, question, reference answer, supporting source passages (when applicable), and adjudication notes. Use appropriate domain expertise and source verification when creating references, particularly for medical and legal content.

### Leakage control

- Keep evaluation questions and references out of adapter training data.
- Separate training, tuning, and test documents/questions where feasible.
- Avoid using evaluation references in prompts or retrieval indexes.
- Version and hash datasets and configurations so results can be reproduced.

### Run protocol

1. Freeze the dataset, model versions, prompts, and retrieval/training settings.
2. Run the same questions through all four approaches.
3. Use consistent decoding parameters and compute environment where possible.
4. Repeat runs when stochastic generation or system load may materially affect results; report the number of runs and aggregation method.
5. Save generated answers, retrieved contexts, citations, errors, and latency.
6. Evaluate outputs using the same references and evaluator versions.
7. Report per-domain and per-question-type results as well as an overall summary.

## 10. Evaluation metrics

| Metric             | What it measures                                        | Method                                                                                         | Applicability                                         |
| ------------------ | ------------------------------------------------------- | ---------------------------------------------------------------------------------------------- | ----------------------------------------------------- |
| Answer correctness | Agreement with a verified reference answer              | Custom Python checks and/or a documented LLM evaluator; human adjudication for uncertain cases | All approaches                                        |
| Faithfulness       | Whether answer claims are supported by supplied context | RAGAS or a documented equivalent                                                               | Retrieval approaches; N/A when no context is supplied |
| Answer relevance   | Whether the answer addresses the question               | RAGAS or a documented equivalent                                                               | All approaches                                        |
| Context precision  | Whether retrieved context is relevant rather than noisy | RAGAS or a documented equivalent                                                               | Retrieval approaches; N/A without retrieval           |
| Context recall     | Whether retrieval found the evidence needed to answer   | RAGAS or a documented equivalent, using reference evidence                                     | Retrieval approaches; N/A without retrieval           |
| Response time      | End-to-end time from request to completed answer        | Python `time`/`time.perf_counter`; report measurement boundary                                 | All approaches                                        |

**N/A is not zero.** For no-RAG, faithfulness, context precision, and context recall should be reported as N/A because no retrieval context exists. State whether response time includes domain classification, retrieval, model calls, and network overhead. Report latency units and summary statistic (for example, median and a percentile).

LLM-based evaluators can be inconsistent. Record evaluator model/version, rubric, prompt, and any human validation procedure. Treat evaluator scores as measurements with limitations, not ground truth.

## 11. Results template

Populate only after experiments. Do not replace pending cells with estimated or illustrative scores.

| Domain      | Question type     | Approach       | Correctness | Relevance |            Faithfulness |       Context precision |          Context recall | Latency |
| ----------- | ----------------- | -------------- | ----------: | --------: | ----------------------: | ----------------------: | ----------------------: | ------: |
| Medical     | Document-grounded | No-RAG         |     Pending |   Pending |                     N/A |                     N/A |                     N/A | Pending |
| Medical     | Document-grounded | Basic RAG      |     Pending |   Pending |                 Pending |                 Pending |                 Pending | Pending |
| Medical     | Document-grounded | Optimized RAG  |     Pending |   Pending |                 Pending |                 Pending |                 Pending | Pending |
| Medical     | Document-grounded | Adapter RAG    |     Pending |   Pending |                 Pending |                 Pending |                 Pending | Pending |
| Legal       | Document-grounded | All approaches |     Pending |   Pending |             Pending/N/A |             Pending/N/A |             Pending/N/A | Pending |
| Technology  | Document-grounded | All approaches |     Pending |   Pending |             Pending/N/A |             Pending/N/A |             Pending/N/A | Pending |
| All domains | General domain    | All approaches |     Pending |   Pending | N/A or defined protocol | N/A or defined protocol | N/A or defined protocol | Pending |

For final reporting, expand grouped rows into one row per approach and domain/question-type combination. Include sample counts and uncertainty or variability where available.

## 12. Analysis and interpretation

- Compare approaches using paired questions, not unrelated test sets.
- Present per-domain results before aggregating; an overall score can hide domain-specific differences.
- Separate document-grounded from general questions.
- Distinguish retrieval failures from generation failures by reviewing retrieved evidence and answer traces.
- Report latency alongside quality; better scores may come with additional retrieval, reranking, or model-call cost.
- Discuss model, dataset, evaluator, and domain coverage limitations.
- Do not infer causation from a system-level comparison when multiple components changed.
- Do not claim one model or adapter is universally best based on a single dataset.

## 13. Risks, limitations, and mitigations

| Risk or limitation                                | Mitigation                                                                          |
| ------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Incorrect or incomplete domain classification     | Track classification errors; allow user correction or an uncertainty route          |
| Poor extraction, chunking, or metadata            | Validate extracted text and source metadata before indexing                         |
| Unsupported answer presented as document-grounded | Require citations for context-based claims and label general model knowledge        |
| Evaluation-set leakage into training              | Keep held-out data isolated and audit training/evaluation overlap                   |
| LLM evaluator bias or variability                 | Record evaluator configuration and validate a sample with human review              |
| Different model capabilities confound comparison  | Reuse a common base where feasible; otherwise disclose system-level comparison      |
| Medical or legal content may be high-impact       | Use verified sources, communicate uncertainty, and avoid professional-advice claims |
| Privacy or licensing constraints on documents     | Confirm authorization, minimize retained data, and follow applicable policies       |

## 14. Expected project outcome

The project will produce:

- Four documented and reproducible question-answering configurations.
- A versioned, held-out evaluation dataset with reference answers and evidence.
- Per-domain and per-question-type results for quality, retrieval, and latency.
- Architecture and implementation documentation, including model and component versions.
- An evidence-based comparison describing observed trade-offs, limitations, and next steps.

The outcome is a measured comparison, not a predetermined ranking. Experimental findings should be added only after the protocol is executed and the data has been reviewed.

## 15. Implementation checklist

- [ ] Confirm the exact base LLM and adapter-compatible model.
- [ ] Confirm whether approach 4 includes retrieval; proposed plan: yes.
- [ ] Confirm dataset sources, permissions, and domain review process.
- [ ] Define document extraction, chunking, embedding, and indexing settings.
- [ ] Define query optimization, keyword search, reranking, and context-selection settings.
- [ ] Implement citations and insufficient-evidence behavior for retrieval approaches.
- [ ] Create and freeze train, tuning, and held-out evaluation splits.
- [ ] Record model, prompt, evaluator, and runtime versions.
- [ ] Run all approaches on the same held-out items.
- [ ] Populate result tables and charts with measured values only.
- [ ] Review safety, privacy, licensing, limitations, and reproducibility before publication.
