# AI Citation Gap Analysis

A brand can appear in an answer while another site gets the link. This script separates those events and lists the questions worth checking.

## Run the sample

`python3 citations.py` · Python 3.9+, standard library only. Five fictional answers across two market/platform pairs.

```text
Review 1 Which hotel has a spa? | guide.example, rival.example
Review 4 Hotel com spa? | no citations
BR B mentions=1/2 owned=1/2 gap=1/1 rival=0/2
US A mentions=2/3 owned=1/3 gap=1/2 rival=2/3
```

In the US sample, both the brand and a competitor's site appear in answer 1. Inspect the guide and competitor page before deciding whether the official spa page needs work. Answer 5 cites a first-party page without naming the brand. It counts toward owned citations only.

## Use a reviewed export

Run `python3 citations.py answers.csv hotel.example rival.example`. Use bare domains. The inline sample shows the CSV format. One row is one observed answer. Use a unique ID per run, yes/no for an independently reviewed brand mention and a pipe-delimited list of absolute URLs. Save the full response and timestamp separately under that ID.

- Mentions, owned citations and competitor citations each use all answers in the group.
- Gap = mentions without a first-party citation / mentions. With zero mentions the rate is undefined.
- Repeated URLs count once per domain per answer. Subdomains count toward their parent. Resolve redirect wrappers before import.

Compare matched prompts, dates, languages and platforms. Review the quoted claim and the cited passage manually. A domain appearing in a citation list does not establish which claim it supported. This script processes exports and makes no requests to AI providers.

---
[Patricia Perez](https://github.com/pperezalves) · International SEO & AI Search
