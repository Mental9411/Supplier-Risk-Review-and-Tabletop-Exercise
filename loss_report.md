# Financial risk model and loss simulation

**Review date:** 30 November 2026  
**Simulation:** 100,000 synthetic years, Python standard-library `random.Random`, seed `20261130`.

## Method
For each risk, the supplied low and high losses are treated as the 5th and 95th percentiles of a conditional lognormal loss distribution. Therefore `mu = (ln(low)+ln(high))/2` and `sigma = (ln(high)-ln(low))/(2×1.6448536)`. Each risk occurs at most once per simulated year, using the supplied annual probability. The annual total is the sum of losses for risks that occur.

## Baseline result
- Simulated mean annual loss: **₹1,309,651**.
- 95th percentile annual loss (one year in twenty): **₹6,346,569**.
- 99th percentile annual loss: **₹12,016,274**.

The 95th percentile is a scenario quantile, not a guaranteed maximum. Monte Carlo results vary with the seed and number of years; the seed and run size are recorded for reproducibility.

## Expected annual loss by risk
| ID | Scenario | Annual probability | Expected annual loss |
|---|---|---:|---:|
| R3 | The booking system is away for two days and the backup does not work | 8% | ₹542,845 |
| R1 | Sandesh SMS loses our message records | 12% | ₹226,913 |
| R5 | A recorder of CamVaani is used to reach the depot network | 10% | ₹217,397 |
| R2 | Somebody uses the shared login of Ghar Helpdesk | 35% | ₹201,967 |
| R6 | A password from the marketing mail is used in the Booking Console | 20% | ₹70,346 |
| R4 | Salary files are sent to the wrong person | 25% | ₹57,597 |

## Budget-constrained portfolio
Budget: **₹1,200,000**. The program enumerates all combinations and chooses the combination with the lowest exact expected annual loss, applying overlapping reductions multiplicatively to each affected risk's occurrence probability.

Selected measures (total **₹1,160,000**):
- **F2 — Restore test with CloudKuteer, twice a year**: ₹350,000, 6 weeks.
- **F3 — Separate network for recorders, remote access only when asked**: ₹420,000, 8 weeks.
- **F4 — Safe file sharing for audit and salary files**: ₹90,000, 3 weeks.
- **F5 — Shorter storage of message records (contract change)**: ₹60,000, 12 weeks.
- **F6 — Second step for the Booking Console**: ₹240,000, 6 weeks.

- Exact expected annual loss after selected measures: **₹497,398**.
- Simulated mean after measures: **₹492,217**.
- Simulated 95th percentile after measures: **₹2,617,158**.
- Reduction in modelled expected annual loss: **62.2%**.

## Important limitations
The probabilities, loss ranges and control-effect percentages are exercise assumptions, not actuarial estimates or vendor-validated facts. The model assumes independence between risk occurrences and applies measure effects to probability only, not severity. It does not model correlated incidents, multi-year impacts, legal penalties, insurance recoveries or implementation failure. Management should validate inputs before using this for real procurement decisions.
