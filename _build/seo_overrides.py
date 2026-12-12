"""Title/description overrides for lab games and blog posts (50-60 / 140-160 chars)."""
LAB = {
 "01":("Scale Arena: Powers-of-Ten Estimation Game · Null Overflow","Scale Arena: bet on size ratios from protons to the observable universe, then watch a powers-of-ten zoom reveal the truth. Free and runs in your browser."),
 "02":("Magnitude Run: Calibration and 90% Intervals · Null Overflow","Magnitude Run: estimate with 90% confidence intervals on a log ruler, scored with a proper scoring rule, then get your own personal calibration report."),
 "03":("Eval Harness: ROC, PR Curves and Thresholds · Null Overflow","Eval harness: set a model's threshold against a precision spec with live ROC and PR curves, then measure your grading agreement with Cohen's kappa."),
 "04":("Prompt Forge: Prompt Injection Red-Team Lab · Null Overflow","Prompt Forge: build a system prompt under a token budget, run regression tests and prompt-injection red-team waves, and version it with diffs."),
 "05":("Secure Ops: Web Attack Tower Defence Game · Null Overflow","Secure Ops: a tower-defence game played against real web attack traffic, with tiered defences and a regex WAF rule writer that has ReDoS protection."),
 "06":("Gradient Descent Golf: 3D Optimizer Game · Null Overflow","Gradient Descent Golf: a 3D browser game where optimisers are golf clubs. Six real loss surfaces a day, from Rosenbrock's banana valley to a cliff."),
 "07":("Overfit or Not: Bias-Variance Workbench · Null Overflow","Overfit or Not: a bias-variance workbench with ridge regression, kNN and decision trees, cross-validation, bootstrap fans and double descent, live."),
 "08":("Attention Lens: Transformer Attention Lab · Null Overflow","Attention Lens: interrogate 12 illustrative attention heads to resolve Winograd pronouns, then build attention by hand on a Q·K workbench. Free."),
 "09":("Neuron Foundry: Train a Neural Net Live · Null Overflow","Neuron Foundry: design and train a neural network live in your browser, and watch its decision boundary form on classic 2-D datasets as it learns."),
 "10":("Embedding Galaxy: 3D Word Vector Explorer · Null Overflow","Embedding Galaxy: fly through 8,000 GloVe word vectors in 3-D, search any word, and solve analogy and odd-one-out puzzles. Free and runs in browser."),
 "11":("CNN Vision Lab: Draw Digits, Fool a Network · Null Overflow","CNN Vision Lab: draw digits for a real in-browser convolutional network, watch its feature maps, see saliency, and craft adversarial pixel edits."),
 "12":("RL Arena: Reinforcement Learning in Dungeons · Null Overflow","RL Arena: train a reinforcement-learning agent live in pixel dungeons with Q-learning and SARSA, value heatmaps and reward shaping. Free in browser."),
}
POST = {
 "calibration-loops-for-genai":("Calibration Loops for GenAI Product Sense · Null Overflow","Why human-in-the-loop magnitude checks beat raw leaderboard chasing when shipping retrieval and tool-use stacks. A field note from the Null Overflow lab."),
 "embedding-drift-on-crt-time":("Embedding Drift, Caught Early: A Field Note · Null Overflow","Vector indexes age quietly. A short field note on monitoring embedding centroid shift in production RAG systems without drowning in dashboards."),
 "eval-harnesses-that-fit-in-a-terminal":("Eval Harnesses That Fit in a Terminal · Null Overflow","Small golden sets, deterministic seeds and readable failure traces: how to keep LLM evaluation harnesses runnable on a laptop and in your CI pipeline."),
 "latency-budgets-as-product-copy":("Latency Budgets as Product Copy for AI Apps · Null Overflow","If p95 is 4.2 seconds, the interface should say so. Why AI products should treat response timing as UX copy, not an infrastructure footnote."),
 "rag-that-respects-permissions":("RAG That Respects Permissions, Not Prompts · Null Overflow","A company chatbot that can read everything will eventually leak something. How to enforce document permissions at retrieval time, not in the prompt."),
 "tool-calling-without-the-circus":("LLM Tool Calling Without the Circus · Null Overflow","Schema discipline, idempotent side effects, and a refusal path that does not invent arguments: practical rules for reliable LLM tool calling."),
 "what-a-theft-detection-pilot-measures":("What a CCTV Theft-Detection Pilot Measures · Null Overflow","Vendors quote accuracy. Store owners need to know how many real events get caught and how many false alerts staff will wave away each shift."),
}
