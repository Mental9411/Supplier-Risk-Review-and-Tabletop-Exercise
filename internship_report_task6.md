# Internship report addendum — Task 6

**Title:** Supplier Risk Review and Tabletop Exercise  
**Organisation in case study:** Ghatpath Coach Lines (fictional)  
**Tools:** Python 3 standard library, CSV, Markdown, LibreOffice / draw.io (optional).

## What the project asked
The capstone asked for a risk-based review of ten suppliers, validation of questionnaire claims against evidence, quantitative financial-risk modelling, selection of security measures under a ₹12,00,000 first-year budget, contract improvements, a supplier-data flow view, a tabletop exercise and a supplier incident-response plan.

## What I did
I preserved the supplied synthetic source data and built a reproducible Python workflow. The workflow assigned suppliers to A/B/C tiers using the supplied criteria, checked 80 questionnaire answers, modelled six annual risks with lognormal conditional loss distributions, simulated 100,000 years using a fixed random seed, and exhaustively compared control portfolios under the budget. I also prepared supplier review notes, draft remediation emails, contract negotiation wording, a 12-month plan, tabletop materials and an incident plan.

## Results to report
Insert the generated values from `out/summary.json` and `loss_report.md`. The supplied dataset contains ten suppliers and 80 questionnaire answers. Seven “yes” responses are challenged as contradicted or stale under the exercise's evidence rules. The model output is a decision-support estimate based on fictional probabilities, loss ranges and control-effect assumptions, not a prediction of actual losses.

## Limitations and what went wrong
The source kit does not contain evidence for every “yes” answer, so unsupported answers are labelled “claimed” rather than treated as confirmed. The tabletop has not been performed by this project build; templates are supplied, but the student must run it with at least four participants and record actual timestamps and learning points. The loss model assumes independent risks and does not include correlated events or legal/insurance recoveries. The legal framework is phased, so the incident plan flags the need to check the effective provisions on the incident date.

## What I learned
Supplier risk depends on data sensitivity, system access and operational dependency, not only supplier size. A questionnaire is a claim, not assurance. Financial risk modelling makes trade-offs explicit, while a tabletop tests whether people know who decides, who communicates and what evidence must be preserved.

## Personalise before submission
Add your name, roll number, college, internship ID, actual dates, GitHub URL, screenshots from your own execution and actual tabletop observations. State which work was assisted by AI tools and what you personally verified. Do not claim to have held the exercise until it has happened.
