"""Lab blog posts. Each: slug, date (ISO), title, dek, lab (related lab number or None), body (HTML)."""
POSTS = [
dict(slug="rag-that-respects-permissions", date="2026-11-07", lab="03",
 title="RAG that respects permissions",
 dek="A company chatbot that can read everything will eventually tell someone something they were never allowed to see. Here is how to stop that at retrieval time, not in the prompt.",
 body="""
<p>The fastest way to build an internal assistant is to index every document into one vector store and let the model answer from whatever comes back. It demos well. It also means a sales rep can ask about salary bands and get a confident, cited answer from an HR spreadsheet.</p>
<h2>Prompts are not access control</h2>
<p>"Only answer from documents the user is allowed to see" in a system prompt does nothing: by the time the model reads that line, the restricted text is already in its context window. The model can't un-read it, and a prompt injection in another document can tell it to ignore the rule. Permission checks have to happen before anything reaches the model.</p>
<h2>Filter at retrieval, using the source system's rules</h2>
<ul>
<li><b>Carry ACLs into the index.</b> Every chunk stores the groups or user IDs that can read its source document, copied from SharePoint, Google Drive, the CRM or SAP at ingest time.</li>
<li><b>Filter in the query, not after it.</b> The vector search runs with a metadata filter for the caller's groups. Post-filtering the top 10 results means a user with narrow access often gets zero useful passages and the bot starts guessing.</li>
<li><b>Resolve identity server-side.</b> The user's groups come from your identity provider on the backend, never from a field the browser sends.</li>
<li><b>Re-sync on change.</b> Permission changes need to reach the index within minutes. A nightly job means a fired contractor keeps access until tomorrow.</li>
</ul>
<h2>Test it like a security feature</h2>
<p>An eval set for a permissioned RAG system needs negative cases: questions a given role should <em>not</em> be able to answer, run as that role, on every release. The pass condition is "I don't have access to that" or a refusal, never a partial leak. Log retrieval results with the caller's identity so an audit can show exactly which chunks a user saw.</p>
<p>None of this is exotic. It is the same least-privilege rule every other system already follows, applied one step earlier than most chatbot tutorials apply it.</p>
"""),
dict(slug="what-a-theft-detection-pilot-measures", date="2026-11-07", lab="11",
 title="What a CCTV theft-detection pilot should measure",
 dek="Vendors quote accuracy. Store owners need to know how many real events get caught and how many pointless alerts their staff will have to wave away each shift.",
 body="""
<p>Computer vision on existing cameras can flag restricted-zone entry, after-hours motion, loitering and items leaving a shelf. Whether it is worth paying for depends on two numbers measured on <em>your</em> footage, not a benchmark.</p>
<h2>Recall: how many real events it caught</h2>
<p>During the pilot, staff or a reviewer label the real incidents on the selected cameras. Recall is caught incidents divided by real incidents. A system with 95% "accuracy" on a public dataset can have far lower recall in a dim stockroom with a fisheye lens.</p>
<h2>Alerts per shift: the number that decides adoption</h2>
<p>Precision matters, but people feel it as interruptions. Twenty false alerts a night and the team mutes the channel in a week. I report false alerts per camera per shift alongside precision, and tune thresholds per camera until that number is something a person will actually look at.</p>
<h2>What else the pilot records</h2>
<ul>
<li><b>Latency:</b> seconds from event to alert with clip attached. An alert that arrives after the person has left is a report, not an alert.</li>
<li><b>Coverage gaps:</b> blind spots, glare windows and cameras whose angle makes the task impossible. Sometimes the fix is moving a camera, not a better model.</li>
<li><b>Cost per camera:</b> edge device or cloud inference, storage, and the hours someone spends reviewing.</li>
</ul>
<h2>Privacy is part of the spec</h2>
<p>Face recognition stays off by default, clips are retained for a short, written period, and signage and local legal requirements are reviewed before go-live. A pilot that skips this is a liability, however good its recall.</p>
<p>The deliverable is a one-page result: recall, alerts per shift, latency and cost on your cameras, and a go or no-go recommendation.</p>
"""),
dict(slug="calibration-loops-for-genai", date="2026-09-10", lab="02",
 title="Calibration loops for GenAI product sense",
 dek="Why human-in-the-loop magnitude checks beat raw leaderboard chasing when shipping retrieval and tool-use stacks.",
 body="""
<p>Most GenAI demos optimise for fluency. Production systems need calibrated confidence: knowing when the model should abstain, escalate, or ask for a narrower question.</p>
<p>Calibration starts with the people building the system. Teams that can't estimate scale (how big the corpus is, what a p95 latency of four seconds feels like, what one wrong answer costs) tune prompts by feel and ship surprises.</p>
<h2>A daily loop</h2>
<p>A practical pattern is a short daily calibration loop: small, timed estimation tasks that force operators to commit to a range before they look at the answer. Over a few weeks you learn whether your 90% intervals contain the truth 90% of the time, or 50%.</p>
<p><a href="/lab/02/">Magnitude Run</a> in the lab is one such loop. Bracketing eight estimates with 90% intervals makes overconfidence visible in a way an accuracy percentage never does.</p>
<h2>Carry it into evals</h2>
<p>The same idea belongs in eval dashboards. Surface off-by-a-factor mistakes (a wrong year, a price ten times too high, a quantity in the wrong unit) separately from small errors. They are rarer, and they are the ones that end up in screenshots.</p>
"""),
dict(slug="embedding-drift-on-crt-time", date="2026-08-28", lab="10",
 title="Embedding drift, caught early",
 dek="Vector indexes age quietly. A short field note on monitoring centroid shift without drowning in dashboards.",
 body="""
<p>Embedding models get swapped, corpora grow, and the way users phrase questions shifts. In a RAG system this shows up first as a slow rise in near-miss retrievals: the right document is ranked sixth instead of first, long before any single metric alarms.</p>
<h2>Two cheap signals</h2>
<ul>
<li><b>Centroid fingerprint per collection.</b> Store the mean embedding of each collection and a few cluster centroids. When new documents or a new model move them past a threshold, someone looks.</li>
<li><b>Nearest-neighbour overlap.</b> Once a week, re-run a fixed set of real queries and compare the top-10 results with last week's. If overlap collapses without a matching content change, something upstream moved.</li>
</ul>
<h2>Re-index before you re-prompt</h2>
<p>When overlap drops, the instinct is to rewrite prompts. Usually the fix is upstream: re-embed the corpus with the current model, re-chunk documents that grew, or add the new vocabulary your users have started using.</p>
<p>To build intuition for what "nearby in embedding space" means, fly around <a href="/lab/10/">Embedding Galaxy</a>.</p>
"""),
dict(slug="eval-harnesses-that-fit-in-a-terminal", date="2026-08-04", lab="03",
 title="Eval harnesses that fit in a terminal",
 dek="Small golden sets, deterministic seeds and readable failure traces: how to keep evals runnable on a laptop.",
 body="""
<p>Evaluation suites tend to grow until nobody runs them locally. Then they only run in CI, results arrive twenty minutes after the change, and people stop reading them.</p>
<h2>Keep a small set that always runs</h2>
<p>Alongside the full suite, keep a golden set of 30 to 100 cases that runs in under a minute. Pick them deliberately: the common questions, the known past failures, and the cases that must be refused.</p>
<h2>Make runs repeatable</h2>
<ul>
<li>Fix temperatures and seeds where the provider allows it, and record the model version with every run.</li>
<li>Cache retrieval results per case so a prompt change is tested against the same context.</li>
<li>Grade with code where you can (exact fields, citations present, JSON valid) and with a rubric model only where you must.</li>
</ul>
<h2>Print failures a person can read</h2>
<p>A failing case should print the question, the retrieved sources, the answer and the reason it failed, in plain text. If understanding a failure needs a dashboard, it won't be understood.</p>
<p>Choosing where to set the pass threshold is its own skill. <a href="/lab/03/">Eval Harness</a> in the lab lets you practise it with live ROC and precision-recall curves.</p>
"""),
dict(slug="tool-calling-without-the-circus", date="2026-07-19", lab="04",
 title="Tool calling without the circus",
 dek="Schema discipline, idempotent side effects, and a refusal path that does not invent arguments.",
 body="""
<p>Agents become risky at the moment they can change something: send an email, update a CRM record, issue a refund. Most incidents come from three gaps.</p>
<h2>1. Loose schemas</h2>
<p>Every tool gets a strict schema: required fields, enums instead of free text, formats for dates and IDs. Validate arguments on the server before execution and return a clear error the model can recover from. Never trust that the model filled a field correctly because the prompt asked it to.</p>
<h2>2. Side effects that can't be retried</h2>
<p>Networks fail and models retry. Give every write an idempotency key so the second attempt does nothing. Anything irreversible (money, deletions, data leaving the company) waits for a human approval step, with the exact action shown.</p>
<h2>3. No way to say "I don't know"</h2>
<p>When a required value is missing, models tend to invent a plausible one: a customer ID, an order number, an email address. Give the agent an explicit path to ask the user or stop, and test that it uses it. Log every call with its arguments so a wrong action can be traced and undone.</p>
<p>For the injection side of this problem, try surviving the red-team waves in <a href="/lab/04/">Prompt Forge</a>.</p>
"""),
dict(slug="latency-budgets-as-product-copy", date="2026-06-30", lab=None,
 title="Latency budgets as product copy",
 dek="If p95 is 4.2 seconds, the interface should say so. Treat timing as UX copy, not an infrastructure footnote.",
 body="""
<p>LLM features are slow compared with the rest of an app, and they vary. A median of 1.5 seconds can hide a p95 of 6. Users don't experience the median; they experience the wait they happened to get.</p>
<h2>Set the budget first</h2>
<p>Decide what each step is allowed: retrieval 300 ms, model first token 1.2 s, tool calls 800 ms each. Measure every step separately so you know which one broke the budget.</p>
<h2>Then design for it</h2>
<ul>
<li><b>Stream</b> the answer as soon as the first tokens arrive.</li>
<li><b>Show real progress</b>: "Searching 3 sources", "Checking your order". Specific beats a spinner.</li>
<li><b>Say when it will be slow.</b> A long report can say "about 30 seconds" up front and be forgiven; a silent 30 seconds will not be.</li>
<li><b>Have a fallback</b> for the slow tail: a smaller model, a cached answer, or a "we'll email it to you" path.</li>
</ul>
<p>Latency is a product decision that happens to be measured by infrastructure. Writing it down where users can see it keeps everyone honest.</p>
"""),
]
