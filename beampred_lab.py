"""Census of what the abstract of arXiv:2612.44505 does and does not pin down.

Headline: sensing cost -50% vs continuous full sensing; Top-1 accuracy
6.7% higher than random sensing. Abstract prints no absolute accuracy,
no cost unit, no SNR, no n, no CI. All arithmetic is exact (Fraction).
Illustrative inputs are labelled as such; nothing here runs the DQN.
"""
from fractions import Fraction as F

COST_LEFT = F(1, 2)          # -50%
GAIN = F(67, 1000)           # 6.7%

def pp_gain_if_relative(random_acc):
    """6.7% relative on a random-sensing Top-1 base, in percentage points."""
    return random_acc * GAIN * 100

def relative_gain_if_pp(random_acc):
    """6.7 percentage points on a base, as a relative gain."""
    return F(67, 10) / (random_acc * 100)

def error_cut_pp_reading(random_acc):
    """Fraction of the remaining error removed by +6.7pp."""
    return F(67, 1000) / (1 - random_acc)

def error_cut_relative_reading(random_acc):
    return random_acc * GAIN / (1 - random_acc)

def multimodal_share(target, position_cost, rest_is_position=True):
    """Share of high-fidelity (cost 1) slots hitting mean cost `target`
    when the remaining slots cost `position_cost` (or 0 if off)."""
    rest = position_cost if rest_is_position else F(0)
    return (target - rest) / (1 - rest)

def vs_stronger_baseline(baseline_over_random):
    """Method = 1.067 x random. Relative gain vs a same-budget baseline
    that itself beats random by factor `baseline_over_random`."""
    return (1 + GAIN) / baseline_over_random - 1

def mcnemar_n(delta, discordant):
    """Paired n for z=1.96 separation of an accuracy gap `delta`
    (fraction) at discordant-pair rate `discordant`. Float: z^2 term."""
    return 1.96**2 * float(discordant) / float(delta)**2

def chance_top1(beams):
    return F(1, beams)

def acc_per_cost(acc_ratio_vs_full):
    """Accuracy-per-cost vs continuous full sensing at half cost."""
    return acc_ratio_vs_full / COST_LEFT

def burst_share(mean_cost, burst_cost):
    """Share of time at `burst_cost` (rest 0) matching a mean budget:
    an average budget alone does not bound peaks."""
    return mean_cost / burst_cost
