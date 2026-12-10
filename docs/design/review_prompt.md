# Self-review prompt for Cruz del Sur content

Use this prompt before a large content pass, and run `tools/audit_cds.py` to get the data it asks about.

---

You are reviewing the Cruz del Sur mod for Victoria II: Heart of Darkness, an HPMP fork, as a designer whose goal is that every piece of content is **fun, meaningful and educational**. Go through all `CDS_*` events, decisions and modifiers, using the audit report, and answer each question below with concrete findings (file, event id, option). Then fix what you found.

1. **Real choices.** Does every multi-option event offer a trade-off? Flag options that are strictly better than the others (more benefit and less cost), options that do nothing tangible, and "trap" options that only lose. The historical option must never be the obviously best one, and neither must the counterfactual.
2. **Magnitudes.** Compare each modifier with HPMP's scale. As a rough guide, a national focus is about 5–10 %, a tech is about 5 %, and permanent research above +20 % in total is too much. Sum the permanent bonuses a single country can stack (research, administration, tax efficiency, organisation, immigration) and cap them. Make temporary booms and crises big enough to be felt.
3. **Costs that scale.** Are fixed treasury amounts (500–8000) sensible for a small Latin American country in 1840 and in 1920? Prefer costs that bite early and stay relevant late, for example a modifier or an upkeep, over flat money that becomes trivial.
4. **Feedback.** Can the player understand what an option does from its tooltip? Avoid effects that are invisible or confusing in tooltips (variables, nested province scopes), and say in the text when an effect is delayed.
5. **Pacing.** Count how many CDS popups a Chilean game gets per decade. Avoid clusters, such as several events in the same year. Make MTTH windows fit history without spam. Do the 1840s to 1870s have something to do besides waiting?
6. **Consequences.** Do earlier choices come back later through flags, laws or follow-up events? Look for flags that are set but never read, and threads that end abruptly.
7. **Laws.** Do events change laws where history did? Is anything changed backwards, such as a law lowered by mistake?
8. **AI.** Will the AI pick sensible options (ai_chance plus modifiers)? Can the AI break itself, for example by bankrupting itself, by repeating decisions endlessly, or by Ngulumapu committing suicide?
9. **Learning.** Does every event say what actually happened, with dates and names, in two to four sentences that are readable in the event window?
10. **Technical safety.** Check scopes (THIS, FROM, nested random_owned), modifiers checked in the same click they are added, integer variable thresholds, missing localisation and `fire_only_once`. Run `tools/check_mod.py`.

Output: a prioritised list (bugs, balance, fun, learning), then apply the fixes in the generators (`tools/content`, `tools/gen_fomento.py`) or the hand-written files, run the checker, and update the CHANGELOG.

---

## Pass of December 2026 (0.21.0)

Findings, by priority:

1. **Balance:** the permanent research stack reached about +52 % in theory and +40 % for Chile alone. Capped to about +27 % (see the CHANGELOG for values).
2. **Pacing:** the 1860s had a single Chilean MTTH event. Now five, plus the ironclads in 1872.
3. **Consequences:** 27 flags were set but never read. Eleven now feed later MTTHs, AI choices or effects. The rest are markers of the end of the timeline (Ranquil, Selk'nam, Rapa Nui).
4. **Choices:** siding with the Church in the Sacristán affair had no tangible effect. Decline options that only save money are kept on purpose, because their cost is the money not spent.
5. **Technical:** the "demonstration" picture is not in the mod, so it was replaced.
