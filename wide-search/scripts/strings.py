"""Ladder search, steps 2 to 7 (step 1, finding bugs and usability problems, is the earlier trial search V3)."""
A=["language model","LLM","coding agent","AI agent","agentic","software agent","generative AI","coding assistant","vibe coding","multi-agent"]
S=["software","code","coding","app","web application","repository","GitHub","program"]
L=dict(
 S2=[[A,["bug reproduction","reproduce bug","issue reproduction","reproducing issue","bug report reproduction","fault localization","bug localization","issue localization","debugging agent"]]],
 S3=[[A,["program repair","issue resolution","issue resolving","resolving GitHub issue","bug fixing","bug fix","SWE-bench","software engineering agent"]]],
 S4=[[A,["patch correctness","patch validation","code review","self-verification","reward hacking","test overfitting","weak test","verification loop","acceptance criteria","agent-generated code","AI-generated pull request","agentic pull request","agent-authored"],S]],
 S5=[[A,["feature request","feature recommendation","feature suggestion","feature ideation","requirements elicitation","missing requirement","implicit requirement","underspecified","unstated","proactive agent","proactive assistance","product manager","product management","user need"],S+["product","requirement"]]],
 S6=[[A,["feature implementation","feature development","repository-level code generation","repository generation","web application generation","web app generation","app generation","application generation","website generation","from scratch","full-stack","vibe coding"],S]],
 S7=[[A,["long-horizon","long-running","long-term maintenance","software evolution","codebase evolution","continuous evolution","autonomous software development","end-to-end software development","autonomous software engineering","self-evolving","self-improving","self-improvement","technical debt","harness engineering","agent harness"],S]],
)
def stemmed(ts): return [t for t in ts if not (t=='agentic' and 'agent' in ts)]
S2=dict(F=L["S2"])
S3=dict(F=L["S3"])
S4=dict(F=L["S4"])
S5=dict(F=L["S5"])
S6=dict(F=L["S6"])
S7=dict(F=L["S7"])
