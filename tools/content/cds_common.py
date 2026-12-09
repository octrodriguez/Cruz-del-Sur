"""Shared helpers for the Cruz del Sur content generators."""
import itertools
import pathlib
import re

MOD = pathlib.Path(__file__).resolve().parents[2] / "CruzDelSur"

# HPMP reform ladders (common/issues.txt), lowest first.
POLITICAL = {
    "vote_franschise": ["none_voting", "landed_voting", "wealth_weighted_voting", "wealth_voting",
                        "universal_weighted_voting", "universal_voting"],
    "public_meetings": ["no_meeting", "yes_meeting"],
    "press_rights": ["state_press", "censored_press", "free_press"],
    "trade_unions": ["no_trade_unions", "state_controlled", "non_socialist", "all_trade_unions"],
    "political_parties": ["underground_parties", "harassment", "gerrymandering", "non_secret_ballots",
                          "secret_ballots"],
    "border_policy": ["closed_borders", "quota_immigration", "open_borders"],
}
SOCIAL = {
    "wage_reform": ["no_minimum_wage", "trinket_wage", "low_minimum_wage", "acceptable_minimum_wage",
                    "good_minimum_wage"],
    "work_hours": ["no_work_hour_limit", "fourteen_hours", "twelve_hours", "ten_hours", "eight_hours"],
    "safety_regulations": ["no_safety", "trinket_safety", "low_safety", "acceptable_safety", "good_safety"],
    "unemployment_subsidies": ["no_subsidies", "trinket_subsidies", "low_subsidies", "acceptable_subsidies",
                               "good_subsidies"],
    "pensions": ["no_pensions", "trinket_pensions", "low_pensions", "acceptable_pensions", "good_pensions"],
    "health_care": ["no_health_care", "trinket_health_care", "low_health_care", "acceptable_health_care",
                    "good_health_care"],
    "school_reforms": ["no_schools", "low_schools", "acceptable_schools", "good_schools"],
    "citizens_rights": ["primary_culture_only", "culture_voting_only", "all_voting_pops"],
    "child_labor": ["child_labor_legal", "child_labor_restricted", "child_labor_illegal"],
}


def _ladder(issue):
    if issue in POLITICAL:
        return "political_reform", POLITICAL[issue]
    if issue in SOCIAL:
        return "social_reform", SOCIAL[issue]
    raise KeyError(issue)


def raise_reform(issue, target, indent=8):
    """Effect lines that raise `issue` to at least `target` (never lower it)."""
    kind, ladder = _ladder(issue)
    pad = " " * indent
    lower = ladder[:ladder.index(target)]
    return "\n".join(
        f"{pad}random_owned = {{ limit = {{ owner = {{ {issue} = {o} }} }} owner = {{ {kind} = {target} }} }}"
        for o in lower)


def lower_reform(issue, target, indent=8):
    """Effect lines that lower `issue` to at most `target` (never raise it)."""
    kind, ladder = _ladder(issue)
    pad = " " * indent
    higher = ladder[ladder.index(target) + 1:]
    return "\n".join(
        f"{pad}random_owned = {{ limit = {{ owner = {{ {issue} = {o} }} }} owner = {{ {kind} = {target} }} }}"
        for o in higher)


def at_least(flags, k):
    """Trigger: at least k of the given country flags are set."""
    if k <= 0:
        return "always = yes"
    if k == 1:
        return "OR = { " + " ".join(f"has_country_flag = {f}" for f in flags) + " }"
    combos = [" ".join(f"has_country_flag = {f}" for f in c) for c in itertools.combinations(flags, k)]
    return "OR = { " + " ".join(f"AND = {{ {c} }}" for c in combos) + " }"


def rd(p):
    return p.read_bytes().decode("cp1252")


def wr(p, s):
    p.write_bytes(s.encode("cp1252"))


def write_modifier_block(name, body):
    """Replace this generator's marked block in event_modifiers.txt."""
    p = MOD / "common" / "event_modifiers.txt"
    s = rd(p)
    s = re.sub(r"#### Cruz del Sur - %s\r?\n.*?#### Cruz del Sur - %s end\r?\n" % (re.escape(name), re.escape(name)),
               "", s, flags=re.S)
    nl = "\r\n" if "\r\n" in s else "\n"
    s = s.rstrip("\r\n") + nl + nl + body.replace("\n", nl)
    wr(p, s)
