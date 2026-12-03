"""Build the redirect-only site for the old "Advanced Math, Properly" URLs.

The course moved into LLM Deep Dive as the "Math in Depth" section, with the same
page structure. Every old page becomes a tiny HTML page that sends the reader (and
search engines, via rel=canonical and an instant meta refresh) to its new address.

Usage: python build_redirects.py [output_dir]   (default: _site)
"""
import html
import pathlib
import sys

NEW_BASE = "https://kdellis135.github.io/llm_deep_dive/math-in-depth/"
OLD_PREFIX = "/advanced_math/"
GOOGLE_SITE_VERIFICATION = "4wk_TQwO4itogZDTSzsoPqNw_EY3_s75b_aJMFK7OjM"

# Every page the old site published, relative to its root ("" is the home page).
PAGES = """
.
start start/how-to-learn start/roadmap
foundations foundations/logic-and-proofs foundations/sets-functions foundations/exp-log-trig foundations/complex-numbers
calculus calculus/limits calculus/derivatives calculus/applications calculus/integrals calculus/series-taylor
linear-algebra linear-algebra/vectors linear-algebra/matrices linear-algebra/linear-systems linear-algebra/vector-spaces
linear-algebra/determinants linear-algebra/orthogonality linear-algebra/eigen linear-algebra/spectral linear-algebra/svd
multivariable multivariable/gradient multivariable/chain-rule multivariable/hessian multivariable/matrix-calculus
multivariable/integrals multivariable/lagrange
probability probability/counting probability/foundations probability/random-variables probability/distributions
probability/joint probability/limit-theorems
statistics statistics/estimation statistics/bias-variance statistics/inference
optimization optimization/convexity optimization/gradient-descent optimization/constrained
information-theory information-theory/entropy information-theory/kl-divergence information-theory/coding
discrete discrete/asymptotics discrete/recurrences discrete/graphs discrete/number-theory
further further/differential-equations further/fourier
reference/notation reference/resources
""".split()

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved: {title}</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
{extra}<script>location.replace({url_js} + location.hash);</script>
</head>
<body>
<p>This page moved to <a href="{url}">{url}</a>.</p>
<p><em>Advanced Math, Properly</em> is now the <strong>Math in Depth</strong> section of
<a href="https://kdellis135.github.io/llm_deep_dive/">LLM Deep Dive</a>.</p>
</body>
</html>
"""

# Unknown paths: map /advanced_math/<anything> to the same path in the new section.
NOT_FOUND = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Moved to LLM Deep Dive</title>
<meta name="robots" content="noindex">
<script>
  var p = location.pathname;
  var rest = p.indexOf({prefix}) === 0 ? p.slice({prefix_len}) : "";
  location.replace({base} + rest + location.hash);
</script>
</head>
<body>
<p>This site moved to <a href="{base_html}">{base_html}</a>.</p>
</body>
</html>
"""


def js(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
    out.mkdir(parents=True, exist_ok=True)
    for page in PAGES:
        rel = "" if page == "." else page + "/"
        url = NEW_BASE + rel
        extra = ""
        if page == ".":
            # Keep Search Console ownership, so the Change of Address tool can be used.
            extra = f'<meta name="google-site-verification" content="{GOOGLE_SITE_VERIFICATION}">\n'
        title = "Math in Depth" if page == "." else page.split("/")[-1].replace("-", " ")
        target = out / rel / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(PAGE.format(title=html.escape(title), url=html.escape(url), url_js=js(url), extra=extra),
                          encoding="utf8")
    (out / "404.html").write_text(
        NOT_FOUND.format(prefix=js(OLD_PREFIX), prefix_len=len(OLD_PREFIX), base=js(NEW_BASE), base_html=html.escape(NEW_BASE)),
        encoding="utf8")
    (out / ".nojekyll").write_text("", encoding="utf8")
    print(f"wrote {len(PAGES)} redirect pages and 404.html to {out}")


if __name__ == "__main__":
    main()
