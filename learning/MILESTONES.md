# Thirty milestones for phase-noise readout

[Textbook bridge](BRIDGE.md) · [Research route](../science/README.md) · [Project](../README.md)

The first twelve milestones assemble the physical and statistical ideas needed to read a weak signal. The remaining eighteen follow the proof from a single transition to a full decision and test where that proof breaks. Each entry names its prerequisites, the inference they support and where to check it.

## Background and preliminaries

### M01 · What is weak about a qubit?

Locate a state on the equatorial disk. Distinguish an unknown direction from a short Bloch vector. This distinction sets the two roles of phase and visibility in the [experiment](../science/model.md).

### M02 · How can random qubits share information?

Use M01 to average a conditional product in two ways. Independent angle averages remove every off-diagonal term. A shared phase average keeps terms with balanced signs. This explains the [physical input](BRIDGE.md).

### M03 · What does a phase step remember?

From M02, compare the mean of a complex phase with the mean of its square. Multiply Fourier coefficients across independent increments to predict a lag. See the [two source laws](../science/model.md).

### M04 · Can equal lag curves hide different dynamics?

Use M03 to match a diffusion to a reset process. Explain why the square of their common first coefficient does not determine either second harmonic. The [comparison](../science/model.md) supplies the numerical example.

### M05 · What does an outcome measure?

Starting from M01, convert a positive effect into a probability by taking a trace. Explain why the equatorial projection of its normalized Bloch vector has length at most one. See [Watrous, sections 2.3.1–2.3.2](BRIDGE.md).

### M06 · What is the best binary decision?

Use M05 to compare the positive and negative spectral parts of the state difference. Recover the equal-prior trace-norm formula from [Watrous, Theorem 3.4](BRIDGE.md).

### M07 · When can more data only help?

From M06, simulate a quantum test by a classical draw, preparation and measurement. Explain which direction of simulation gives an upper bound. See the [reverse experiment](../science/converse.md).

### M08 · Why can different tests tie on one quartet?

Combine M04 and M06 to diagonalize the two-entry difference. Then sum the absolute differences of the 16 sign probabilities. The [bridge calculation](BRIDGE.md) shows why the two successes agree.

### M09 · Which distance governs many weak records?

Use M08 to compute the second moment of the relative probability difference. Explain why a rare large change can carry more information than many small ones with equal total absolute change. Revisit the [quartet](BRIDGE.md).

### M10 · How do likelihoods accumulate?

Use M09 to expand a log likelihood. Identify a centered linear term, the negative half-variance drift and the condition that suppresses cubic errors. See the [likelihood limit](../science/blocks.md).

### M11 · What survives adaptive measurement?

Combine M05 and M10. Condition on a preceding record and use completeness to center the next component. Distinguish conditional centering from independence in the [immediate receiver bound](../science/converse.md).

### M12 · What must a sharp comparison prove?

Bring M02, M07 and M09–M11 together. Explain why the problem calls for a feasible measurement and a matching upper experiment at a fixed decision error. Identify what each receiver retains in the [model](../science/model.md).

## Narrative and innovation

### M13 · How does a string acquire a phase?

Use M02–M03 to expand one density matrix element. Count the charge carried by each gap and remove words with nonzero total charge. Follow the [site expansion](../science/score.md).

### M14 · When can two laws first disagree?

Use M13 to show that reaching height k and returning requires at least 2k steps. Test what happens if a lower coefficient vanishes. This gives the [exact scope of invisibility](../science/score.md).

### M15 · Which operator collects all first differences?

From M14 construct the two opposite words and their gap weights. Explain why the [block observable](../science/score.md) includes both directions and why it can couple overlapping quartets.

### M16 · What is lost by counting only neighbors?

Sum M15 over translations, then over gap lengths. Separate the bulk coefficient from the bounded endpoint loss. Compare the resulting [energy](../science/score.md) with the [consecutive fractions](../verification/README.md).

### M17 · Why are there two constants?

Combine M09 and M15–M16. Compute a normalized trace square and a squared diagonal in the common-axis basis. Explain why the ratio depends only on the order. See [the two normalizations](../science/score.md).

### M18 · Where is expansion around white noise safe?

Use M13 and M17 to bound the operator remainder on short blocks. Contrast it with a pair test separating either complete train from white noise. Locate the [scaling obstruction](../science/score.md).

### M19 · How can the receiver make independent blocks?

From M02 and M14 rotate an entire block by one random angle and discard it. Explain why a rotation on every individual site would destroy the desired signal. See the [exact cut](../science/blocks.md).

### M20 · How can both constants be attained?

Combine M17–M19. Give the measurement and classical decision rule for each class, specifying which operation requires quantum storage. Check the [two protocols](../science/blocks.md).

### M21 · How does a block test give a success curve?

Use M10, M16 and M20 to sum the variances, bound the largest increment and integrate the limiting Gaussian likelihood. The [calculation](../science/blocks.md) also explains the cost of the discarded tail.

### M22 · Why can extra reset flags help the proof?

Use M07 and M19 to contrast a deliberate cut with a physical reset revealed to a hypothetical receiver. Derive the longest-segment and segment-count bounds in [the flag construction](../science/converse.md).

### M23 · What if the segment states do not commute?

Use M07, M18 and M22 to diagonalize the relative operator. Reconstruct both states from a single preparation rule. Compare the [proof](../science/converse.md) with the [exact three-site test](../verification/README.md).

### M24 · Can a global measurement exploit the cuts?

Combine M16, M21 and M23. Sum the errors on the revealed segments and explain why the unrestricted upper experiment has the same limiting information as the joint test. See [the joint converse](../science/converse.md).

### M25 · What can feedback recover from earlier signs?

Use M11 and M15 to order tuples by their last site. Condition before this site and iterate the bound rank by rank. Identify the indispensable common conjugation in the [chronological proof](../science/converse.md).

### M26 · Why is average variance insufficient?

Use M10 and M25 to compare a policy that chooses a single axis at random with one that fixes the axis in advance. Complete the predictable variance by revealing extra signs. See [the adaptive limit](../science/converse.md).

### M27 · What is the cost at a desired accuracy?

Combine M21, M24 and M26. Invert the limiting success using monotonicity in train length. Explain the difference between a ratio of sample counts and a ratio of accuracies in the [decision law](../science/model.md).

### M28 · Why can waiting change a measurement?

Revisit M25 with a pair of sites whose axes depend on later signs. Separate singleton, middle-pair and same-side coefficients. Explain how cancellation becomes reinforcement in the [delayed test](../science/delay.md).

### M29 · Can the local gain survive a long record?

Use M16 and M28 to charge rare triggers, missing endpoints and every term connecting two delayed pairs. Compare the [tail bounds](../science/delay.md) to the [exact arithmetic](../verification/README.md).

### M30 · What survives when the correlation time grows?

Connect M12, M27 and M29. State the sharp result with its fixed-law limit, then explain why it cannot quantify the advantage of entangling gates alone. Compare the [scope](../README.md) with the [earlier channel problem](../references/related-work.md).

Starting with M08, M15 and M25, identify the middle-gap coefficient, sum its square and show which part of the chronological bound still holds. Compare the [two-half phase test](../science/cubic.md) with the [full absolute moment](../science/continuous.md). Explain why a squared norm alone cannot certify the joint lower bound.

Compare M02 and M25 with the [pure-state quartet](../science/quartets.md). Compute the variance of each score when two excitations are rare. Explain why matching the four-site success no longer determines a constant sample ratio.
