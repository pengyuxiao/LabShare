# Evaluation Dataset V3 Audit

Requirement: size=100; intent categories=10; template families=16; maximum samples per template family=7; exact duplicates=0; near duplicates=0; average pairwise semantic similarity=manual review required (lexical proxy 0.31).

Recommendation: size=100; resource count=8; 0 relevant=7; 1 relevant=18; 2+ relevant=75.

RAG: size=60; single-document=40; cross-document=10; unanswerable=10; template families=18; exact duplicates=0; near duplicates=1; leakage audit=passed (no filenames, section titles, or copied source sentences in questions).
