# advanced_math (moved)

**Advanced Math, Properly** is now the **Math in Depth** section of LLM Deep Dive:

🌐 https://kdellis135.github.io/llm_deep_dive/math-in-depth/
📦 Source: [kdellis135/llm_deep_dive](https://github.com/kdellis135/llm_deep_dive) (`docs/math-in-depth/`)

All 45 lessons, the interactive figures, lesson progress and the MIT lecture links moved over with the same page structure.
LLM Deep Dive is the single source of truth; this repository no longer holds the course.

## What this repository does now

It only serves redirects, so old links and search results keep working. `build_redirects.py` writes one small page per old URL
(`https://kdellis135.github.io/advanced_math/<page>/` → `https://kdellis135.github.io/llm_deep_dive/math-in-depth/<page>/`)
plus a `404.html` that maps any other old path the same way. Every push to `main` runs it and deploys the result to GitHub Pages
(`.github/workflows/deploy.yml`).

The full history of the course up to the move is in this repository's git history.
