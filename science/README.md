# From a hidden phase to a decision

[Project](../README.md) · [Proof tools and earlier work](../references/related-work.md) · [Finite checks](../verification/README.md)

Imagine looking for a sudden reset in a stream of faint signals. You cannot see a reset directly. You can only test which of two laws generated the stream. A smooth random walk and a process with sudden resets can have exactly the same correlation at every lag. To tell them apart one can look at four times, adding the first two phases and subtracting the last two. The middle time interval now carries twice the phase.

That observation identifies a signal, but it leaves a measurement problem. Each quartet shares sites with many others. Measuring one quartet at a time may destroy the evidence in another. The solution measures one observable built from all the quartets within a block. The converse accounts for the information left across block boundaries.

## Read in order

1. [The experiment and decision law](model.md) define the two receiver classes and explain what eightfold savings mean in absolute sample counts.
2. [The first surviving coherence](score.md) follows a phase through the tensor product. Its largest excursion selects the order of the correlation. Two different ways of summing its squared amplitudes give the two constants.
3. [The two readouts](blocks.md) erase dependence across cuts by averaging over one phase per block. A likelihood calculation turns a squared amplitude into an error probability.
4. [The matching upper bounds](converse.md) reveal sparse resets for free. A classical simulation bounds arbitrary collective tests. Conditional orthogonality bounds adaptive one-site measurements.
5. [The delayed measurement](delay.md) uses a few future outcomes to change the axes on two earlier qubits. The proof charges the neighboring sites, all distant terms and the ends of every block.

## When the noise laws also change

[Short records](cubic.md) start from a different scaling. Compare the double phase of two halves and bound every measurement on arrival. The [continuous limit](continuous.md) keeps every quartet, explains why the absolute moment matters and gives a larger certified gap.

## What to take away

The ratio measures the cost of destroying each qubit immediately. It combines two permissions enjoyed by a joint receiver, the ability to wait and the ability to interfere outputs. The delayed example separates these permissions. It shows why the entire factor cannot be assigned to entangling gates.

The absolute signal still falls rapidly with the order of the hidden harmonic. For the fixed-law drift and reset comparison, halving visibility multiplies the leading sample count by 256 in **both** receiver classes. Changing the measurement changes the prefactor. Changing the source can change which power is relevant.

## When the single-qubit state approaches vacuum

The [pure-state quartet](quartets.md) uses the same charge paths with a different diagonal distribution. The conditional probability of landing on either informative string is small. A coherent measurement can distinguish such trials from the rest.

## [How much phase information remains when samples are missing?](missing-sites.md)

With independent known erasures and retention p, distinguishing weak mixed phase streams at first differing harmonic k costs order (p r²)^(−2k) emitted slots, even as p vanishes.
