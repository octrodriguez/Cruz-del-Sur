"""Generate the Cruz del Sur game-setup event chain.

The HPMP game options live as decisions (decisions/Setup.txt,
decisions/additional features.txt, decisions/00_organization_decisions.txt).
This script copies the `effect` block of each option decision into the
options of a start-of-game event chain, so the behaviour stays identical to
the original decisions.

Outputs (Windows-1252):
    CruzDelSur/events/CDS_GameSetup.txt
    CruzDelSur/localisation/00_CDS_setup.csv

Usage (from the repository root):
    python tools/gen_setup_events.py
"""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
MOD = ROOT / "CruzDelSur"
DECISION_FILES = [
    MOD / "decisions" / "Setup.txt",
    MOD / "decisions" / "additional features.txt",
    MOD / "decisions" / "00_organization_decisions.txt",
]
ENCODING = "cp1252"
BASE_ID = 7710000
SUMMARY_ID = BASE_ID + 99
PICTURE = "deliberation"
HIDE_FLAG = "permanently_hide_options"


# ---------------------------------------------------------------------------
# Decision effect extraction
# ---------------------------------------------------------------------------

def strip_comments(text: str) -> str:
    return re.sub(r"#[^\n]*", "", text)


def balanced_block(text: str, open_idx: int) -> str:
    """Return the content between the brace at open_idx and its match."""
    depth = 0
    for i in range(open_idx, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1:i]
    raise ValueError("Unbalanced braces")


def load_effects() -> dict:
    effects = {}
    for path in DECISION_FILES:
        text = strip_comments(path.read_text(encoding=ENCODING))
        for m in re.finditer(r"(?m)^\s*([A-Za-z0-9_]+)\s*=\s*\{", text):
            name = m.group(1)
            if name in ("political_decisions", "potential", "allow", "effect",
                        "ai_will_do", "limit", "modifier"):
                continue
            body = balanced_block(text, m.end() - 1)
            em = re.search(r"\beffect\s*=\s*\{", body)
            if em and name not in effects:
                effects[name] = balanced_block(body, em.end() - 1)
    return effects


EFFECTS = load_effects()


def effect_of(decision: str) -> list:
    if decision not in EFFECTS:
        raise KeyError(f"Decision '{decision}' not found")
    lines = [l.strip() for l in EFFECTS[decision].strip().splitlines()]
    return [l for l in lines if l]


# ---------------------------------------------------------------------------
# Question definitions
# ---------------------------------------------------------------------------
# Each question: (key, title, description, [(option text, [decisions]), ...])
# The questions are chained in order. A question may carry a "year_lt" value:
# it is then skipped when the game date is past that year.

RECOMMENDED = [
    "option_fix_crisis",
    "enable_splendid_isolation",
    "enable_russian_isolation",
    "enable_crimeamod_subsidies",
    "option_disable_workplace_events",
]

QUESTIONS = [
    dict(key="CRISIS_TIMING", title="Setup: Crisis Timing",
         desc="Crises (and the Great Wars they can spark) are locked until after 1886 "
              "and the research of Revolution and Counter-revolution. This avoids "
              "absurd crises such as a free Ireland in 1840 or a world war during "
              "the Scramble for Africa.",
         options=[("Keep the default (after 1886)", []),
                  ("Unlock crises in 1870", ["unlock_crisis_in_1870"]),
                  ("Enable crises from the start", ["option_disable_hpm_crisis"])]),
    dict(key="CRISIS_FIX", title="Setup: Crisis War Fix",
         desc="HPM crises can end in a white peace because the casus belli fails a "
              "check and gets invalidated (the so-called truce bug). This fix "
              "corrects it.",
         options=[("Apply the fix", ["option_fix_crisis"]),
                  ("Leave crises as they are", [])]),
    dict(key="ISOLATION", title="Setup: Great Power Isolation",
         desc="Splendid Isolation keeps the United Kingdom out of Great Power "
              "alliances until 1870, the formation of Germany, or the loss of first "
              "place. Russian Isolation keeps Russia away from alliances with the "
              "western powers until 1890 (Prussia/Germany and Austria excepted).",
         options=[("Both", ["enable_splendid_isolation", "enable_russian_isolation"]),
                  ("Only British Splendid Isolation", ["enable_splendid_isolation"]),
                  ("Only Russian Isolation", ["enable_russian_isolation"]),
                  ("Neither", [])]),
    dict(key="SUBSIDIES", title="Setup: AI Subsidies",
         desc="Crimeamod-style subsidies stop the AI from subsidising unprofitable "
              "factories, which otherwise tends to bankrupt it.",
         options=[("Enable Crimeamod-style subsidies", ["enable_crimeamod_subsidies"]),
                  ("Keep the default", [])]),
    dict(key="DIFFICULTY", title="Setup: AI Difficulty", prompt=True,
         desc="Harder AI makes the AI use tariffs more effectively, so it has more "
              "money to spend on armies, navies and industry.",
         options=[("Normal AI", []),
                  ("Harder AI", ["enable_harder_ai"])]),
    dict(key="VIC3_MODE", title="Setup: Victoria 3 Mode", prompt=True,
         desc="Allows any economic policy to build, close and expand factories and "
              "railroads, as far as Victoria II allows. Takes effect after one "
              "monthly tick. Warning: this mode can be buggy.",
         options=[("Keep the vanilla economic policies", []),
                  ("Enable Victoria 3 mode", ["enable_victoria3_mode"])]),
    dict(key="EARLY_SOCIALISM", title="Setup: Early Socialism",
         desc="Socialism and Communism become available after 1848 instead of "
              "1860/1870. Not extensively tested.",
         options=[("Enable", ["enable_early_socialism"]),
                  ("Keep the default dates", [])]),
    dict(key="ANARCHO", title="Setup: Anarcho-Liberals",
         desc="Stops the anarcho-liberal ideology from spawning. May slightly "
              "improve performance.",
         options=[("Keep anarcho-liberals", []),
                  ("Disable them", ["option_disable_anarcho_liberals"])]),
    dict(key="PARTY_LOYALTY", title="Setup: Starting Party Loyalty",
         desc="Removes all starting party loyalty. If kept, the AI removes it "
              "anyway in 1841.",
         options=[("Keep it", []),
                  ("Remove it", ["option_disable_starting_party_loyalty"])]),
    dict(key="INFAMY", title="Setup: Infamy",
         desc="Reduced infamy lowers infamy gains for everyone. Usually meant for "
              "multiplayer.",
         options=[("Normal infamy", []),
                  ("Reduced infamy", ["enable_lower_infamy_mode"])]),
    dict(key="DISMANTLE", title="Setup: Early Dismantlement",
         desc="Allows the Dismantlement casus belli from the start of the game.",
         options=[("Enable", ["enable_early_dismantle_cb"]),
                  ("Keep the default", [])]),
    dict(key="CORING", title="Setup: Coring with the Province Selector",
         desc="Allows using the province selector building to core a state over "
              "15 years.",
         options=[("Enable", ["enable_target_coring"]),
                  ("Keep it disabled", [])]),
    dict(key="TRADE_POLICY", title="Setup: Trade Policy Decisions",
         desc="Trade policy decisions help the AI save money and let historically "
              "protectionist countries (the US, Russia) levy heavy tariffs.",
         options=[("Keep them", []),
                  ("Disable them globally", ["disable_trade_policy_globally"])]),
    dict(key="EVENT_SPAM", title="Setup: Recurring Events",
         desc="Workplace events (The Old Man and the Sea, Blood and Iron Mine...) "
              "can get spammy. Bankruptcy events give a casus belli and other "
              "effects when a country goes bankrupt on you (the AI keeps them "
              "either way).",
         options=[("Keep both", []),
                  ("Disable workplace events", ["option_disable_workplace_events"]),
                  ("Disable bankruptcy events", ["option_disable_bankruptcy_events"]),
                  ("Disable both", ["option_disable_workplace_events",
                                    "option_disable_bankruptcy_events"])]),
    dict(key="NAMES", title="Setup: Province Names",
         desc="By default provinces use their English name when one exists. "
              "Localized names use the local language instead (Torino, Napoli, "
              "Antwerpen...).",
         options=[("English names", []),
                  ("Localized names", ["option_localized_names"])]),
    dict(key="OCCITANIA", title="Setup: Occitania",
         desc="Releases Occitania from France at the start. It will not be "
              "released again if France is dismantled.",
         options=[("Do not spawn Occitania", []),
                  ("Spawn Occitania", ["option_spawn_occitania"])]),
    dict(key="EIC", title="Setup: East India Company",
         desc="Transfers India to the East India Company for a while. The UK later "
              "integrates it through a decision. Not tested by HPMP.",
         year_lt=1837,
         options=[("Keep India as in history", []),
                  ("Enable the EIC minimod", ["option_spawn_eic"])]),
    dict(key="EXTRAS", title="Setup: Extras",
         desc="Scrapped tags enable Iberia, Byzantium and Babylonia and their "
              "decisions (untested, no flavour). Easter eggs re-enable a few "
              "vanilla joke events.",
         options=[("Neither", []),
                  ("Scrapped tags", ["option_enable_fantasy_countries"]),
                  ("Easter eggs", ["option_enable_easter_eggs"]),
                  ("Both", ["option_enable_fantasy_countries",
                            "option_enable_easter_eggs"])]),
    dict(key="MOBILIZATION", title="Setup: Mobilization Bug Fix",
         desc="Fixes the vanilla bug that leaves ghost units when a mobilizing "
              "country is annexed. Only disable it if it causes problems.",
         options=[("Keep the fix", []),
                  ("Disable the fix", ["option_disable_mobilization_bug"])]),
]


# ---------------------------------------------------------------------------
# Writers
# ---------------------------------------------------------------------------

def indent(lines, n):
    pad = "\t" * n
    return [pad + l for l in lines]


def goto(index: int) -> list:
    """Effect lines that fire question `index` (skipping year-gated ones)."""
    if index >= len(QUESTIONS):
        return [f"country_event = {SUMMARY_ID}"]
    q = QUESTIONS[index]
    if "year_lt" not in q:
        return [f"country_event = {BASE_ID + 1 + index}"]
    year = q["year_lt"]
    skip = goto(index + 1)
    return [
        f"random_owned = {{ limit = {{ owner = {{ NOT = {{ year = {year} }} }} }} "
        f"owner = {{ country_event = {BASE_ID + 1 + index} }} }}",
        f"random_owned = {{ limit = {{ owner = {{ year = {year} }} }} "
        f"owner = {{ {' '.join(skip)} }} }}",
    ]


PROMPTED = [i for i, q in enumerate(QUESTIONS) if q.get("prompt")]
PROMPT_BASE = BASE_ID + 50


def goto_prompted(k: int) -> list:
    """Effect lines that fire the k-th prompted question of the recommended path."""
    if k >= len(PROMPTED):
        return [f"country_event = {SUMMARY_ID}"]
    return [f"country_event = {PROMPT_BASE + 1 + k}"]


def option_block(name_key, decisions, extra=(), ai_factor=None):
    out = ["option = {", f'\tname = "{name_key}"']
    for d in decisions:
        out.append(f"\t# {d}")
        out += indent(effect_of(d), 1)
    out += indent(list(extra), 1)
    if ai_factor is not None:
        out.append(f"\tai_chance = {{ factor = {ai_factor} }}")
    out.append("}")
    return out


def event_block(eid, key, options, header=()):
    out = ["country_event = {", f"\tid = {eid}",
           f'\ttitle = "{key}_TITLE"', f'\tdesc = "{key}_DESC"',
           f'\tpicture = "{PICTURE}"']
    out += indent(list(header), 1)
    for o in options:
        out += indent(o, 1)
    out.append("}")
    return out


def build():
    events = ["# Cruz del Sur - game setup event chain.",
              "# GENERATED by tools/gen_setup_events.py - do not edit by hand.", ""]
    loc = {}

    # Welcome event
    key = "CDS_SETUP_WELCOME"
    loc[f"{key}_TITLE"] = "Cruz del Sur: Game Setup"
    loc[f"{key}_DESC"] = (
        "Welcome to Cruz del Sur. Before the game starts, choose how to configure "
        "the optional game rules inherited from HPMP. The recommended settings "
        "apply the crisis war fix, British and Russian isolation, Crimeamod-style "
        "AI subsidies and disable the spammy workplace events. You will still be "
        "asked about AI difficulty and Victoria 3 mode. Settings cannot be "
        "changed later.")
    header = ["fire_only_once = yes",
              "trigger = {", "\tai = no",
              "\tNOT = { has_global_flag = cds_setup_started }", "}",
              "mean_time_to_happen = { days = 1 }",
              "immediate = { set_global_flag = cds_setup_started }"]
    opts = [
        option_block(f"{key}_A", RECOMMENDED,
                     extra=[f"set_global_flag = {HIDE_FLAG}"] + goto_prompted(0)),
        option_block(f"{key}_B", [],
                     extra=[f"set_global_flag = {HIDE_FLAG}"] + goto(0)),
        option_block(f"{key}_C", []),
    ]
    loc[f"{key}_A"] = "Use the recommended settings"
    loc[f"{key}_B"] = "Customize each setting"
    loc[f"{key}_C"] = "Configure them myself with decisions (HPMP style)"
    events += event_block(BASE_ID, key, opts, header) + [""]

    # Questions
    for i, q in enumerate(QUESTIONS):
        key = f"CDS_SETUP_{q['key']}"
        loc[f"{key}_TITLE"] = q["title"]
        loc[f"{key}_DESC"] = q["desc"]
        opts = []
        for j, (text, decisions) in enumerate(q["options"]):
            okey = f"{key}_{chr(ord('A') + j)}"
            loc[okey] = text
            opts.append(option_block(okey, decisions, extra=goto(i + 1)))
        events += event_block(BASE_ID + 1 + i, key, opts,
                              ["is_triggered_only = yes"]) + [""]

    # Recommended path: prompted questions only (same localisation keys)
    for k, i in enumerate(PROMPTED):
        q = QUESTIONS[i]
        key = f"CDS_SETUP_{q['key']}"
        opts = [option_block(f"{key}_{chr(ord('A') + j)}", decisions,
                             extra=goto_prompted(k + 1))
                for j, (_, decisions) in enumerate(q["options"])]
        events += event_block(PROMPT_BASE + 1 + k, key, opts,
                              ["is_triggered_only = yes"]) + [""]

    # Summary
    key = "CDS_SETUP_DONE"
    loc[f"{key}_TITLE"] = "Cruz del Sur: Setup Complete"
    loc[f"{key}_DESC"] = ("The game rules are set and the option decisions have "
                          "been hidden. Good luck!")
    loc[f"{key}_A"] = "Let history begin"
    events += event_block(SUMMARY_ID, key, [option_block(f"{key}_A", [])],
                          ["is_triggered_only = yes"]) + [""]

    for k, v in loc.items():
        assert ";" not in v, k

    (MOD / "events" / "CDS_GameSetup.txt").write_text(
        "\r\n".join(events), encoding=ENCODING, newline="")
    header = "Key;English;French;German;Polish;Spanish;Italian;Swedish;Czech;Hungarian;Dutch;Portuguese;Russian;Finnish;"
    rows = [header] + [f"{k};{v};;;;;;;;;;;;;" for k, v in loc.items()]
    (MOD / "localisation" / "00_CDS_setup.csv").write_text(
        "\r\n".join(rows) + "\r\n", encoding=ENCODING, newline="")
    print(f"{len(QUESTIONS)} questions, {len(loc)} localisation keys")


if __name__ == "__main__":
    build()
