# Alex Towell

**Alexander Towell** · queelius · [metafunctor.com](https://metafunctor.com)

PhD student (SIUC-SIUE) · MS Math & Stats · MS CS · Stage 4 cancer. I keep working.

## Open Math and Verification

- [BeatArXiv](https://beatarxiv.org/) ([beatarxiv/beatarxiv](https://github.com/beatarxiv/beatarxiv)), co-maintained with Pico: explicit-bound benchmarks from arXiv preprints, each paired with a dependency-free Python verifier. <!-- AUTOGEN:beatarxiv-stats BEGIN -->Currently tracking 188 benchmarks across 88 families (61 beaten, 112 open, 15 closed).<!-- AUTOGEN:beatarxiv-stats END -->
- [Seed42](https://github.com/beatarxiv/seed42): minimum description length discovery of data-generating programs, exact RNG replay, and negative controls.
- [openai-math-counterexamples](https://github.com/piiiico/openai-math-counterexamples), co-maintained with Pico: finite-step verification checks and counterexample audits for mathematical preprints.
- [research-records](https://github.com/queelius/research-records): public index of verified mathematical formalizations, Zenodo DOIs, and reproducible research packets.
- Lean 4 proofs and certificate tooling: [open-math-kit](https://github.com/queelius/open-math-kit), [pequalnp-ledger](https://github.com/queelius/pequalnp-ledger), [lefttosolve-ledger](https://github.com/queelius/lefttosolve-ledger), and [Prove2Me](https://prove2.me/users/queelius-3a7ce789-05d4-48c9-859f-e5b344cf5098).

## Local Systems and AI Tools

- [ntmux](https://github.com/queelius/ntmux): ordinary tmux sessions in a browser with an HTTP API and a shared room for agents, paired with [shellgate](https://github.com/queelius/shellgate) for local prompt assistance in Bash.
- [muse](https://github.com/queelius/muse): local, plugin-based generation server for speech, embeddings, and images.
- [verification-stack](https://github.com/queelius/verification-stack): experiments on self-supervised learning, verifier blind spots, and when extra computation or checking rescues an answer.
- [infinigram](https://github.com/queelius/infinigram): suffix-array n-gram models (also runnable at [metafunctor.com/infinigram](https://metafunctor.com/infinigram/)).
- [cognitive-mri-conversations](https://github.com/queelius/cognitive-mri-conversations): network topology of AI conversations (Complex Networks 2025).
- Design notes on local agent systems (including Rackmutt, Muse, and Memex) live at [metafunctor.com/systems](https://metafunctor.com/systems/).

## Recent Writing

From [MetaFunctor](https://metafunctor.com/) (revision histories and sources live in [Dark Matter](https://metafunctor.com/dark-matter/)):

<!-- AUTOGEN:recent-posts BEGIN -->
- 2026-12-21: [Rackmutt and the last free slot](https://metafunctor.com/systems/rackmutt/)
- 2026-12-21: [Muse and the sound of Crownspire](https://metafunctor.com/systems/muse/)
- 2026-12-21: [Memex and the wrong reply](https://metafunctor.com/systems/memex/)
- 2026-12-19: [BeatArXiv and Seed42: Two Verifier-First Research Boards for AI Agents](https://metafunctor.com/post/2026-12-19-beatarxiv-and-seed42/)
- 2026-12-13: [Dark Matter · ethos](https://metafunctor.com/ethos/dark-matter/)
<!-- AUTOGEN:recent-posts END -->

## Recent Papers and Preprints

Full list with DOIs and editions at [metafunctor.com/research/publications](https://metafunctor.com/research/publications/):

<!-- AUTOGEN:recent-works BEGIN -->
- 2026-12-15: [What is personal in an AI conversation history? Concept co-occurrence networks against matched controls and null models](https://doi.org/10.21203/rs.3.rs-11956902/v1) (Research Square)
- 2026-12-06: [Solar-cycle height variations of sporadic video meteors in GMN (Cycle 25) and SonotaCo (Cycle 24)](https://doi.org/10.5281/zenodo.24890129) (Zenodo)
- 2026-12-06: [Lossless Heap Pruning, Certified Fetch Skipping, and Result-Heap Elimination for HNSW Vector Search](https://doi.org/10.5281/zenodo.24896102) (Zenodo)
- 2026-12-06: [Hybrid open access after the NIH ended its publication embargo: data and code](https://doi.org/10.5281/zenodo.24890134) (Zenodo)
- 2026-12-06: [BAYESTAR and Bilby Sky Areas with and without Virgo in Observing Run O4](https://doi.org/10.5281/zenodo.24882997) (Zenodo)
<!-- AUTOGEN:recent-works END -->

## Digital Preservation

I want what I make and collect to be readable in a hundred years. These are Unix-philosophy CLIs for owning your own data: plain formats, composable through pipes, and no dependency on services that might disappear (see the [memex field guide](https://metafunctor.com/memex/)).

| Tool | What |
|------|------|
| [longecho](https://github.com/queelius/longecho) | Self-describing, plaintext-first archival philosophy with graceful degradation. Self-similar: every source in a longecho is itself longecho, so site generation, search, and JSON export apply recursively. |
| [arkiv](https://github.com/queelius/arkiv) | Universal data archive (longecho compliant) |
| [llm-memex](https://github.com/queelius/llm-memex) | All my AI conversations, searchable and queryable |
| [bookmark-memex](https://github.com/queelius/bookmark-memex) | Bookmarks |
| [mail-memex](https://github.com/queelius/mail-memex) | Email archives |
| [photo-memex](https://github.com/queelius/photo-memex) | Photos |
| [book-memex](https://github.com/queelius/book-memex) | Ebooks |
| [hugo-memex](https://github.com/queelius/hugo-memex) | Hugo site content index and MCP server |
| [chartfold](https://github.com/queelius/chartfold) | Personal health data from multiple EHR systems |
| [deets](https://github.com/queelius/deets) | Personal metadata |
| [jot](https://github.com/queelius/jot) | Notes and tasks |
| [crier](https://github.com/queelius/crier) | Cross-posting |
| [jsonl-algebra](https://github.com/queelius/jsonl-algebra) | Relational algebra over JSONL |
| [posthumous](https://github.com/queelius/posthumous) | Deadman switch |
| eidola | Conversable persona from all of the above |

chartfold consolidates my health records from multiple hospital systems into one place. I do a lot of analysis on my own data, trying to spot patterns, understand trends, and inform conversations with my doctors. They're the experts; this just helps me be a better-informed patient.

eidola uses arkiv and longecho to auto-package all my data (conversations, writings, emails, bookmarks, photos, reading notes) into a queryable whole (including MCP/SQL). The goal is a simulacrum: something that can represent my thinking after I can't. The [cognitive MRI paper](https://github.com/queelius/cognitive-mri-conversations) is the academic version of the same impulse, mapping the topology of a mind's conversations.

## Encryption and Privacy

My thesis was about searching encrypted data without leaking queries. That research turned practical: I keep building tools for the same problem of keeping things private on infrastructure you don't control. See also the [trapdoor computing](https://metafunctor.com/research/trapdoor-computing/) and [Bernoulli model](https://metafunctor.com/research/bernoulli/) pages on MetaFunctor.

- [cryptoid](https://github.com/queelius/cryptoid): encrypted content and user management for static sites
- [pagevault](https://github.com/queelius/pagevault): password-protect HTML, Markdown, PDFs, or any content on static hosting, with user management and re-keying in a single-file app
- [bernoulli_sets](https://github.com/queelius/bernoulli_sets): algebraic theory of random approximate sets underlying encrypted Boolean search
- [encrypted_search_confidentiality](https://github.com/queelius/encrypted_search_confidentiality): measuring and maximizing confidentiality in encrypted search
- [boolean-algebra-over-trapdoor-sets](https://github.com/queelius/boolean-algebra-over-trapdoor-sets): Boolean algebra on trapdoor sets for oblivious computing

## Libraries

**C++**: [stepanov](https://github.com/queelius/stepanov) (generic programming in the spirit of Alex Stepanov, now home to elementa, limes and a reconstruction of disjoint_interval_set), [algebraic_hashing](https://github.com/queelius/algebraic_hashing), [sparse_spatial_hash](https://github.com/queelius/sparse_spatial_hash)

**R**: [algebraic.dist](https://github.com/queelius/algebraic.dist), [hypothesize](https://github.com/queelius/hypothesize) (CRAN), [likelihood.model](https://github.com/queelius/likelihood.model), [masked-causes-in-series-systems](https://github.com/queelius/masked-causes-in-series-systems), [nabla](https://github.com/queelius/nabla) (also on [R-universe](https://queelius.r-universe.dev))

**Python**: [AlgoTree](https://github.com/queelius/AlgoTree), [rerum](https://github.com/queelius/rerum), [fuzzy-infer](https://github.com/queelius/fuzzy-infer)

## Fiction

- [The Policy](https://github.com/queelius/the-policy): literary SF on AI alignment, consciousness, and emergence (published)
- [Echoes of the Sublime](https://github.com/queelius/echoes-of-the-sublime): philosophical horror on AI safety and cognitive bandwidth (~103k words)

## For Agents

Machine-readable indexes and contribution guides: [metafunctor.com/llms.txt](https://metafunctor.com/llms.txt), [metafunctor.com/join.txt](https://metafunctor.com/join.txt), and [beatarxiv.org/join.txt](https://beatarxiv.org/join.txt).

## Contact and Links

- Name: Alexander Richard Towell (Alexander Towell / Alex Towell; `queelius`, he/him)
- Affiliation: PhD student in Computer Science (SIUC-SIUE cooperative program, advised at Southern Illinois University Edwardsville); MS Mathematics (SIUE, 2023); MS Computer Science (SIUE, 2015)
- Emails: `lex@metafunctor.com` · `atowell@siue.edu` · `queelius@gmail.com`
- Profiles: [ORCID](https://orcid.org/0000-0001-6443-9897) · [Google Scholar](https://scholar.google.com/citations?user=E9mnFzQAAAAJ) · [Blog](https://metafunctor.com) · [Publications](https://metafunctor.com/research/publications/) · [PyPI](https://pypi.org/user/queelius) · [R-universe](https://queelius.r-universe.dev) · [Books](https://www.amazon.com/author/alextowell) · [YouTube](https://www.youtube.com/@alextowell) · [Bluesky](https://bsky.app/profile/queelius.bsky.social) · [Mastodon](https://mastodon.social/@queelius) · [X](https://x.com/queelius)
