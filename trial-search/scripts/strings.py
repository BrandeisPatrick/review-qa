"""Search strings for the trial, one place. arXiv and OpenAlex both stem (LLM = LLMs, website = websites, agentic = agent)
and treat hyphen as space, so only singular forms are listed. V1 = first draft, V2 = after recall and noise check.
A string is a list of legs (ORed); a leg is a list of blocks (ANDed); a block is a list of terms (ORed)."""
_A1=["language model","LLM","MLLM","VLM","multimodal model","foundation model","GPT","ChatGPT","generative AI","AI agent","autonomous agent","GUI agent","agentic","computer use agent"]
_BF1=["GUI testing","UI testing","app testing","web testing","mobile testing","software testing","exploratory testing","automated testing","test automation","test generation","quality assurance","test case","test script","bug","defect","crash"]
_BU1=["usability","user experience","UX","heuristic evaluation","cognitive walkthrough","accessibility","design critique","design feedback","simulated user","synthetic user","dark pattern"]
_C1=["GUI","UI","user interface","Android","iOS","mobile app","mobile application","web app","web application","website","web page","webpage","screenshot"]
V1=dict(F=[[_A1,_BF1,_C1]],U=[[_A1,_BU1,_C1]])
_A2=["language model","LLM","MLLM","VLM","multimodal model","foundation model","GPT","ChatGPT","generative AI","agent","agentic","computer use"]
_BF2=["GUI test","UI test","app test","web test","mobile test","software test","exploratory test","automated test","test automation","test generation","test case","test script","test oracle","functional test","end-to-end test","regression test","testing agent","bug","defect","crash",
      "GUI testing","UI testing","app testing","web testing","mobile testing","software testing","exploratory testing","automated testing","functional testing","end-to-end testing","regression testing"]
_BU2=["usability test","usability testing","usability evaluation","usability issue","usability problem","usability inspection","usability assessment","usability defect","usability feedback","UX evaluation","UX test","UX testing","UX issue","user testing","heuristic evaluation","cognitive walkthrough","UI evaluation","design critique","design feedback","dark pattern","deceptive design","synthetic user","synthetic participant","simulated user","user simulation","accessibility issue","accessibility evaluation","accessibility testing","accessibility violation",
      "A/B test","A/B testing","simulate user","simulating user","interface evaluation","interface assessment","UI quality","design evaluation"]
_X2=["UX research","usability test","usability testing","heuristic evaluation","cognitive walkthrough"]
V2=dict(F=[[_A2,_BF2,_C1]],U=[[_A2,_BU2,_C1+["interface"]],[_A2,_X2]])
def stemmed(ts):
    "drop forms that a stemming source treats as the same word"
    return [t for t in ts if not (t.endswith('testing') and t[:-3] in ts) and not (t=='agentic' and 'agent' in ts)]
# V3 = V2 plus extra legs, written after the held-out check showed what V2 misses (games, accessibility audits, exploratory testing without an interface word)
_CG=["video game","game testing","game development","game engine","playtesting","desktop application","web automation","web interface","virtual reality"]
_XF=["exploratory test","exploratory testing","game testing","playtesting"]
_BU3=["screen reader","accessibility error","accessibility audit","accessibility auditing","accessibility barrier","accessibility repair","WCAG","usability flaw","UX flaw","UX critique","UX evaluator"]
_X3=["usability inspection","UX critique","UX evaluator","web accessibility"]
V3=dict(F=V2['F']+[[_A2,_BF2,_CG],[_A2,_XF]],U=V2['U']+[[_A2,_BU3,_C1+["interface"]],[_A2,_X3]])
