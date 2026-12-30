# Methodology and assumptions

## Supplier tiers
Apply the exact exercise rules: A if full access, more than 500,000 records, or cannot operate without supplier for one day; otherwise B if personal data or system access; otherwise C.

## Questionnaire statuses
- `wrong`: direct evidence contradicts the supplier's yes answer, including a stale assurance certificate where the exercise says evidence older than 12 months is not evidence.
- `claimed`: supplier answered yes but no current evidence in this kit confirms it.
- `no`: supplier answered no.
- `confirmed`: reserved for affirmative claims supported by evidence; this kit does not provide broad enough evidence to mark a yes control as confirmed.

## Loss distribution
For each risk, supplied low/high loss values are treated as conditional 5th/95th percentiles of a lognormal distribution. Annual occurrence is Bernoulli with the supplied probability; each risk occurs at most once per year.

## Control portfolio
Enumerate all 256 measure combinations. For each risk, multiply residual probability factors for each selected measure that lists that risk. Select the lowest exact expected annual loss subject to first-year cost <= ₹12,00,000. This is a model optimisation, not a substitute for procurement judgement.
