# World Disasters channel: project plan

A separate YouTube channel (not StickDad History) about real disasters around the world:
what happened, why it happened, the people who lived through it, and what changed afterwards.
English narration for viewers in the US, UK, Canada and Australia. The owner writes in
Vietnamese: reply in Vietnamese, write scripts, titles and descriptions in English.

## Format
- **Narrator only.** No father and son, no living-room framing. One calm documentary voice.
- 8–10 minute episodes, plus Shorts cut from each one.
- Same drawing system as StickDad History (`index.html`, `tools/`): stick figures with round
  white heads, thick ink outlines, period costumes. New scenes and props go in `index.html`.
- Structure of every episode:
  1. Cold open: the minutes before (a normal day, one detail that will matter).
  2. The world it happened in (place, year, why people were there).
  3. The chain of small mistakes or natural signs.
  4. The event itself, told through a few named people.
  5. Rescue, aftermath, the help that came from outside.
  6. Why it happened, who was blamed, what we still argue about.
  7. What changed because of it (laws, science, safety) and one closing image.

## Tone and YouTube safety (stricter than the history channel)
- Respect the victims. No jokes about deaths, no "fun facts" about suffering. Light humor only
  about ordinary life before the event, if at all.
- Nothing graphic: never describe injuries or bodies in detail, never draw them. Use numbers
  and plain words ("nearly two thousand people lost their lives").
- Avoid "kill", "murder", "blood", "gore", "dismember". Prefer "lost their lives", "died",
  "did not survive", "were injured".
- Focus on causes, courage, rescue and lessons. Every episode ends on what people learned.
- Prefer events 50+ years old. Recent disasters (survivors' families still grieving) only with
  extra care, and never in thumbnails with victims.
- Thumbnails: the cause or the moment before (a burning ship, a cracked dam), never victims.
- Facts: give ranges where historians disagree ("about 1,800, some count nearly 2,000").
- Copyright: no real photos or footage. Everything drawn by our code; music from
  `tools/make-music.py`.

## Channel name ideas (owner to check availability on YouTube)
| Name | Why |
|---|---|
| **Moments Before** | Every episode opens in the minutes before; works for any disaster |
| The Day It Happened | Plain, searchable |
| Disaster Unfolded | Says what the channel does: step by step |
| Stick Figure Disasters | Matches the art style; less serious feel |
| History's Darkest Days | Strong, but heavier |

Recommended: **Moments Before** (tagline: "Every disaster starts as an ordinary day.").

## Episode list (first season, around the world)
| # | Event | Country | Year | Hook |
|---|---|---|---|---|
| 1 | **Halifax Explosion** | Canada | 1917 | Two ships, twenty minutes, the biggest man-made blast before the atomic bomb |
| 2 | Great Molasses Flood | USA | 1919 | A wave of syrup taller than a house |
| 3 | Pompeii | Italy (Roman Empire) | 79 | A city that ignored the warning signs |
| 4 | Great Lisbon Earthquake | Portugal | 1755 | Earthquake, tsunami and fire on one holy day |
| 5 | Great Fire of London | England | 1666 | A bakery, a dry summer and an east wind |
| 6 | Krakatoa | Indonesia | 1883 | The loudest sound in recorded history |
| 7 | Johnstown Flood | USA | 1889 | A rich men's lake and a dam nobody fixed |
| 8 | Great Kantō Earthquake | Japan | 1923 | Lunchtime fires across Tokyo |
| 9 | Tunguska Event | Russia | 1908 | A forest flattened by something from the sky |
| 10 | Chernobyl | Ukraine (USSR) | 1986 | A safety test that went wrong |

## Status
- Episode 1 script: `disasters/scripts/01-halifax-explosion.md` (narration done; scenes and frames next).
- To do: channel name, logo and banner; new scenes for episode 1 (harbor, ships, Richmond
  district, rail yard, snowstorm); voice (ElevenLabs connector or Gemini, see the main CLAUDE.md).
