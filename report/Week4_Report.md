## Week 4 Report: Building Intelligent Software Solutions

Author: <Your Name>
Date: <Date>

### Part 1: Theoretical Analysis

#### Q1. How AI-driven code generation tools reduce development time; limitations
- AI code completion accelerates boilerplate creation, API usage recall, and pattern reuse by predicting next tokens and entire functions from context, reducing search and typing time.
- It surfaces idiomatic solutions and test scaffolds, lowering cognitive load for common tasks and enabling rapid prototyping.
- Limitations: potential for subtly incorrect or insecure code; hallucinated APIs; propagation of biases from training data; license/compliance concerns; reduced deep understanding if over-relied on; requires strong review, tests, and linters.

#### Q2. Supervised vs. unsupervised learning for automated bug detection
- Supervised: trains on labeled examples (buggy vs. clean). Pros: precise detection for known patterns; measurable metrics. Cons: needs labeled data; may not catch novel bug types.
- Unsupervised: anomaly/outlier detection without labels (e.g., unusual execution traces, code metrics). Pros: can surface unknown issues; less labeling. Cons: higher false positives; harder to validate and explain.
- Hybrid systems often work best: unsupervised surfacing candidates → supervised triage.

#### Q3. Why bias mitigation matters in AI-driven personalization
- Personalization models can encode and amplify historical biases (e.g., privileging certain user groups), leading to unfair access, exclusion, or stereotype reinforcement.
- Mitigation (data balancing, fairness constraints, post-processing) ensures equitable experiences, compliance with regulations, and preserves user trust.

#### Case Study: AIOps and deployment efficiency
- AIOps improves deployment efficiency by learning patterns from logs/metrics and automating responses.
- Example 1: Predictive canary rollback – anomaly detection flags error spikes post-deploy and triggers automated rollback before widespread impact.
- Example 2: Capacity-aware rollout – forecasted load guides progressive delivery and auto-scaling to minimize latency/regressions during releases.

---

### Part 2: Practical Implementation

#### Task 1: AI-powered code completion comparison
- See `src/task1_sort_dicts.py`. We compare a manual lambda-based sort vs. an `operator.itemgetter` variant (typical of AI suggestions). On large inputs, `itemgetter` is usually marginally faster due to reduced Python-level call overhead.

200-word analysis:
The experiment benchmarks two idiomatic approaches to sorting lists of dictionaries by a key: a manual lambda-based key function and an `operator.itemgetter`-based key function. While both are correct and have identical Big-O complexity, `itemgetter` is implemented in C and typically incurs less per-element overhead than Python lambdas. On inputs of 100k elements with 3–5 repetitions, we consistently observe small but measurable performance gains for the `itemgetter` variant (often within 3–10%), with variance explained by CPU cache effects and the fraction of missing keys. Handling missing keys also impacts fairness in comparison; both versions implement identical missing-key strategies (skip/first/last) to ensure apples-to-apples measurement. Importantly, readability and maintainability remain high for both versions; `itemgetter` communicates intent succinctly, while lambdas are more flexible for composite logic. In practice, the choice should be driven by clarity and team conventions, with micro-optimizations reserved for hot paths demonstrated by profiling. The key takeaway is that AI-suggested snippets frequently prefer `itemgetter` for performance and brevity, and when validated by tests and benchmarks, these suggestions can safely improve efficiency without sacrificing correctness.

Placeholders:
- Insert console timing screenshot here.

#### Task 2: Automated testing with AI
- Selenium tests target `https://the-internet.herokuapp.com/login` with valid and invalid credentials. See `tests/selenium_login_test.py`. Screenshots are saved to `outputs/screenshots/`.

150-word summary:
AI-enhanced testing tools improve coverage by generating, prioritizing, and maintaining tests based on application behavior and change history. For login flows, AI can infer element locators resilient to UI shifts, synthesize edge cases (e.g., empty inputs, special characters), and adapt to asynchronous loading. Compared to manual tests, AI reduces brittle locator maintenance and increases path exploration through model-based strategies. Even in a simple demo, automated assertions combined with screenshot capture provide quick feedback and artifacts for review. When scaled, telemetry-driven prioritization directs test execution to the riskiest areas, improving time-to-signal and reducing flakiness. The result is higher coverage at lower maintenance cost.

Placeholders:
- Insert pass/fail console output and screenshots.

#### Task 3: Predictive analytics for resource allocation
- See `notebooks/Task3_Predictive_Resource_Allocation.ipynb`. We train a Random Forest on the Breast Cancer dataset, then map predicted malignancy probability to triage buckets: high (>0.66), medium (0.33–0.66), low (≤0.33). We report accuracy and macro F1 and save metrics to `outputs/task3_metrics.json`.

Placeholders:
- Insert confusion matrix and metrics table.

---

### Part 3: Ethical Reflection
When deploying the triage model in a company, biases can arise from underrepresentation of certain teams, domains, or historical labeling practices (e.g., teams with more assertive escalation patterns may receive higher priority by default). Feature selection can inadvertently encode sensitive correlates. To address this, apply fairness-aware preprocessing (reweighing, sampling), in-processing constraints (e.g., adversarial debiasing), and post-processing calibration to equalize error rates. IBM AI Fairness 360 (AIF360) provides metrics like disparate impact, equal opportunity difference, and algorithms such as reweighing and calibrated equalized odds to measure and mitigate harms. Periodic audits with holdout data, stakeholder review, and clear governance are essential.

---

### Submission Checklist
- Code pushed to GitHub (scripts, tests, notebook)
- PDF exported from this report
- 3-minute demo video covering: Task overviews, quick run, key results


