# Watch & say: hand-off, run 37

Twenty new sets, 396 tiles, 396 stills, on `claude/run-37`. Fourteen from the plan's list and the six never drawn from the owner's first list. Every size here was measured from the files on the branch; 1 KB is 1,024 bytes.

**One set came out smaller than twenty:** `feeling-faces` has 16 tiles (4 x 4), because a face alone cannot say four more feelings. The other nineteen have 20. **No set was left undrawn.**

Nothing from an earlier run changed: no set, picture or `manifest.json` entry. `actions/hand-off.md` stays as it is. The one older file with a change is `actions/build-grid-gif.py`, see below.

| Plan | Title | Folder | Tiles | Kind | Canvas | Grid |
|---|---|---|---|---|---|---|
| 1 | Cooking verbs | `cooking-verbs` | 20 | motion | 710 x 944 | 616.4 KB |
| 2 | Make and do | `make-and-do` | 20 | motion | 710 x 944 | 598.1 KB |
| 3 | Science words | `science-words` | 20 | still | 710 x 944 | 60.0 KB |
| 4 | Feeling faces | `feeling-faces` | 16 | motion | 710 x 768 | 575.6 KB |
| 5 | Quantity words | `quantity-words` | 20 | motion | 710 x 944 | 250.1 KB |
| 6 | Quality words | `quality-words` | 20 | still | 710 x 944 | 41.9 KB |
| 7 | Tricky verbs | `tricky-verbs` | 20 | motion | 710 x 944 | 488.0 KB |
| 8 | Illness words | `illness-words` | 20 | still | 710 x 944 | 59.9 KB |
| 10 | Eating verbs | `eating-verbs` | 20 | motion | 710 x 944 | 445.9 KB |
| 11 | Injury vocabulary | `injury-vocabulary` | 20 | still | 710 x 944 | 53.6 KB |
| 12 | Move verbs | `move-verbs` | 20 | motion | 710 x 944 | 626.3 KB |
| 13 | Liquid actions | `liquid-actions` | 20 | motion | 710 x 944 | 394.4 KB |
| first list | Travel | `travel` | 20 | motion | 710 x 944 | 445.0 KB |
| first list | Phone and computer | `phone-and-computer` | 20 | motion | 710 x 944 | 326.5 KB |
| first list | Repair actions | `repair-actions` | 20 | motion | 710 x 944 | 545.2 KB |
| first list | Action and result | `action-and-result` | 20 | motion | 710 x 944 | 444.3 KB |
| first list | Daily routine | `daily-routine` | 20 | motion | 710 x 944 | 442.6 KB |
| first list | At the shop | `at-the-shop` | 20 | motion | 710 x 944 | 567.4 KB |
| 9 | Reply like a pro | `reply-like-a-pro` | 20 | still | 710 x 1064 | 76.0 KB |
| 14 | Sounds | `sounds` | 20 | motion | 710 x 944 | 561.5 KB |

All twenty grids together are 7.4 MB.

## To register them

- `grid` is `actions/<folder>/watch-and-say-grid-<folder>.gif`, or `.webp` for the five stills. `seconds` is 3 for a motion set, and a still takes none.
- `still` is `actions/<folder>/01-<folder>-<word>.webp`: lower case, spaces as hyphens. Every tile has one, 960 x 960.
- Copy the words from the lists here: they are in the grid's own order.
- The set ids and the Gurmukhi titles are not chosen here.

## Sentences as labels

"Reply like a pro" needed a label of up to 27 characters under a tile of 154 pixels. **Two lines, not a wider tile:** the picture keeps its 154 x 128, the strip under it is 24 pixels taller, and the canvas is 710 x 1064 instead of 710 x 944. All its labels have one size, 18 pixels. The labels carry no comma, full stop, question mark or apostrophe, because the file name of the still is made from the label.

`build-grid-gif.py` got one optional setting for this, `LINES = 2` in the drawing script. Without it nothing changes: all the grids drawn before were rebuilt with the new file, and it writes the same bytes as the old file did. (`animal-groups` rebuilds to other bytes than the committed file, and it did so before this change as well. Its file is not touched.)

## Smaller files than the plan said

The plan expects 500 to 650 KB for a motion grid. Eight came out between 250 and 490 KB because less of the picture moves: quantity words, phone and computer, liquid actions, daily routine, action and result, travel, eating verbs, tricky verbs. They have the same 30 frames and 3.00 seconds. "Reply like a pro" (76.0 KB) and the other stills are inside 39 to 84 KB.

`actions/props.py` is new: people, hands, food and signs that these sets share. The drawing scripts need it, the site does not.

# The twenty sets

## Cooking verbs (`actions/cooking-verbs/`)

- **Grid:** `watch-and-say-grid-cooking-verbs.gif`, 616.4 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** peel (15.8), chop (14.0), slice (14.0), grate (20.2), crush (15.1), mix (29.7), whisk (21.8), knead (10.4), roll (20.9), pour (13.6), sprinkle (15.2), stir (17.2), boil (15.4), fry (17.9), steam (18.1), grill (23.6), roast (15.3), bake (9.5), toast (7.5), mash (18.0)
- **Weak:** None fail. "Mash" and "whisk" lean on their tools. "Grill" and "roast" differ by the rack and the spit.
- **Dropped:** None worth naming.
- **Commit:** 5ac030e

## Make and do (`actions/make-and-do/`)

- **Grid:** `watch-and-say-grid-make-and-do.gif`, 598.1 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** make tea (16.5), do the dishes (18.8), make the bed (11.5), do the laundry (17.2), make a mess (28.6), do the cleaning (18.7), make a list (11.9), do the shopping (25.2), make a mistake (28.5), do homework (20.9), make a noise (22.7), do exercise (16.3), make a call (18.2), do your hair (32.9), make friends (21.1), do the ironing (14.2), make a wish (27.1), do a puzzle (16.4), make money (21.8), do the gardening (22.2)
- **Weak:** "Make money" is coins on a stall and could be read as "sell". "Make a mistake" leans on the red cross.
- **Dropped:** Make a decision, make an effort, do your best, do a favour (no picture).
- **Commit:** e2914f1
- **Note:** Make and do stand in turn, column by column, so the two verbs are always beside each other.

## Science words (`actions/science-words/`)

- **Grid:** `watch-and-say-grid-science-words.webp`, 60.0 KB, 4 x 5, 710 x 944, still WebP, no seconds
- **Words (20), in the grid's own order, with each still's size in KB:** atom (30.2), molecule (14.9), cell (24.0), DNA (35.4), solid (21.2), liquid (20.3), gas (25.0), experiment (22.7), magnet (13.4), gravity (15.3), circuit (11.0), lens (22.8), shadow (16.6), reflection (8.4), orbit (19.5), telescope (16.1), microscope (11.2), germs (39.0), skeleton (21.3), fossil (27.9)
- **Weak:** "Lens" reads as "magnifying glass" and "experiment" as "scientist".
- **Dropped:** Energy, force, chemical, evidence (no picture); planet, volcano, battery (other sets have them).
- **Commit:** 93646e3

## Feeling faces (`actions/feeling-faces/`)

- **Grid:** `watch-and-say-grid-feeling-faces.gif`, 575.6 KB, 4 x 4, 710 x 768, GIF, 30 frames, 3.00 s loop
- **Words (16), in the grid's own order, with each still's size in KB:** happy (16.6), sad (15.3), angry (18.1), scared (18.4), surprised (16.7), disgusted (14.6), in love (16.7), in pain (20.7), sleepy (14.0), bored (16.3), excited (24.6), worried (17.0), shy (16.3), embarrassed (19.7), confused (18.0), suspicious (13.2)
- **Weak:** As stills, "worried" is near "scared" and "shy" is near "happy".
- **Dropped:** Relieved (drawn, then cut: it read as sighing or asleep); proud, calm, annoyed, nervous, lonely, jealous (a face alone cannot say them).
- **Commit:** 929989c
- **Note:** **Sixteen tiles, 4 x 4.** The same boy in every tile, so only the feeling changes.

## Quantity words (`actions/quantity-words/`)

- **Grid:** `watch-and-say-grid-quantity-words.gif`, 250.1 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** all (15.6), most (15.6), some (15.9), none (17.4), many (21.5), few (10.5), much (5.5), little (5.1), more (9.9), less (14.0), enough (16.4), too much (11.8), whole (36.4), half (28.0), full (6.2), empty (8.5), each (35.5), both (22.2), another (10.6), double (17.0)
- **Weak:** "Much" (any glass being filled) and "another" (one more) need the movement. "Both" could be "two".
- **Dropped:** A lot, plenty (= many), several (= some), every (= each), extra (= another), any (no picture).
- **Commit:** 9b2e94c
- **Note:** The same laddoos and the same milk all the way through. A small file for a motion grid, because little moves.

## Quality words (`actions/quality-words/`)

- **Grid:** `watch-and-say-grid-quality-words.webp`, 41.9 KB, 4 x 5, 710 x 944, still WebP, no seconds
- **Words (20), in the grid's own order, with each still's size in KB:** big (11.1), small (12.4), long (5.4), short (5.2), thick (9.3), thin (5.2), heavy (12.8), light (12.3), clean (9.8), dirty (16.4), wet (10.0), dry (13.2), sharp (19.9), blunt (8.3), tight (17.4), loose (17.3), new (13.3), old (11.6), fresh (12.5), rotten (17.8)
- **Weak:** "Small" needs the big tile beside it. "Blunt" leans on "sharp".
- **Dropped:** Hot and cold (weather has them); hard and soft, strong and weak, rough and smooth, cheap and expensive (no single picture).
- **Commit:** 437c8e2
- **Note:** Ten pairs, side by side: two pairs in each row.

## Tricky verbs (`actions/tricky-verbs/`)

- **Grid:** `watch-and-say-grid-tricky-verbs.gif`, 488.0 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** bring (17.2), take (17.1), come (16.4), go (14.8), lend (18.7), borrow (18.0), look (21.2), watch (13.6), hear (17.8), listen (20.3), remember (21.5), forget (18.7), remind (27.1), leave (14.7), lose (16.9), find (18.9), lie (10.1), lay (15.3), miss (15.3), spend (13.7)
- **Weak:** "Lend" and "borrow" are one scene, and the person in colour does it. "Lie" barely moves. "Bring" and "come", "take" and "go" differ by the umbrella only.
- **Dropped:** Say, tell, speak, talk (language, not a picture); reach, arrive (= come); see (= look).
- **Commit:** b7d0c42
- **Note:** The words come from the site's own pages: bring, take, come, go; lend, borrow; look, see, watch; remember, remind, forget; lie, lay; miss, spend. The girl in yellow is "me".

## Illness words (`actions/illness-words/`)

- **Grid:** `watch-and-say-grid-illness-words.webp`, 59.9 KB, 4 x 5, 710 x 944, still WebP, no seconds
- **Words (20), in the grid's own order, with each still's size in KB:** fever (20.3), cough (14.0), sneeze (17.7), runny nose (17.8), headache (23.3), earache (23.7), toothache (20.8), sore throat (20.2), stomach ache (19.0), backache (16.4), nausea (21.7), vomiting (15.9), dizziness (21.7), fainting (14.1), shivering (20.5), breathlessness (17.3), rash (16.0), itching (20.9), chickenpox (21.0), pink eye (19.2)
- **Weak:** "Fever" shares its red face with "hot". "Nausea" and "vomiting" are neighbours. "Pink eye" needs its arrow.
- **Dropped:** Weakness, fatigue, diarrhoea, insomnia, infection, allergy (no single picture); blocked nose (= runny nose).
- **Commit:** b7cb039
- **Note:** What the ill person feels, not the medicine: the hospital set has that.

## Eating verbs (`actions/eating-verbs/`)

- **Grid:** `watch-and-say-grid-eating-verbs.gif`, 445.9 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** bite (17.0), chew (21.1), swallow (13.9), taste (16.8), lick (25.0), suck (20.4), sip (16.1), gulp (19.6), slurp (26.3), crunch (19.7), nibble (23.4), gobble (26.1), scoop (15.1), dip (13.3), blow on (16.1), feed (18.2), share (25.3), spit out (18.4), choke (19.6), burp (19.1)
- **Weak:** "Choke" as a still could be "shocked". "Nibble" needs the bites to add up. "Suck" could be "drink".
- **Dropped:** Munch (= chew), drink (= gulp), eat (every tile).
- **Commit:** cdffb62

## Injury vocabulary (`actions/injury-vocabulary/`)

- **Grid:** `watch-and-say-grid-injury-vocabulary.webp`, 53.6 KB, 4 x 5, 710 x 944, still WebP, no seconds
- **Words (20), in the grid's own order, with each still's size in KB:** cut (15.9), scratch (17.2), graze (12.2), bleeding (11.9), bruise (14.8), bump (20.2), black eye (17.4), nosebleed (20.9), burn (20.5), scald (27.9), sunburn (23.1), blister (10.6), splinter (11.6), sting (20.0), dog bite (15.8), scar (17.5), sprain (15.7), swelling (14.4), broken bone (24.5), broken tooth (12.4)
- **Weak:** "Scar" is thin at tile size. "Bleeding" is close to "cut". "Sprain" leans on its red glow.
- **Dropped:** Wound, injury, concussion, pain (no picture); fracture (= broken bone); stitches (shows the treatment, not the injury).
- **Commit:** 0bd8776

## Move verbs (`actions/move-verbs/`)

- **Grid:** `watch-and-say-grid-move-verbs.gif`, 626.3 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** walk (13.5), run (15.1), jump (11.2), hop (13.2), skip (17.4), crawl (14.0), climb (13.0), roll (11.1), slide (15.0), swing (22.0), spin (16.1), bend (13.1), stretch (14.8), push (16.8), pull (17.9), lift (16.0), carry (16.1), drag (15.2), throw (15.0), kick (15.5)
- **Weak:** "Hop" is near "run" in a single still. "Skip" is with a rope. "Bend" shares its ball with "pick up".
- **Dropped:** Turn, stop, stand, chase, escape, follow (they need a story).
- **Commit:** f730559
- **Note:** The same boy in every tile. The largest file of the run, and still under the cap.

## Liquid actions (`actions/liquid-actions/`)

- **Grid:** `watch-and-say-grid-liquid-actions.gif`, 394.4 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** pour (17.3), fill (9.1), overflow (13.6), spill (8.3), drip (5.9), leak (9.5), flow (13.8), drain (20.7), splash (10.7), spray (15.3), squirt (13.8), soak (13.6), float (7.1), sink (7.5), stir (13.1), dissolve (11.6), freeze (15.3), melt (10.3), boil (21.8), evaporate (11.7)
- **Weak:** "Evaporate" and "drain" need the movement: as stills they are a puddle and a sink. "Fill" as a still is a running tap.
- **Dropped:** Gush and trickle (= flow, drip), bubble (= boil), sprinkle (cooking verbs), dip (eating verbs).
- **Commit:** 50c4ebe
- **Note:** The same blue water throughout.

## Travel (`actions/travel/`)

- **Grid:** `watch-and-say-grid-travel.gif`, 445.0 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** pack (7.3), wave goodbye (17.9), hail a taxi (17.0), queue (28.3), show ticket (30.0), check in (18.5), wait (18.9), board (15.8), fasten seat belt (18.6), take off (11.8), land (10.2), collect bags (16.1), get on (17.2), get off (16.6), get lost (23.9), ask the way (27.8), take a photo (17.0), refuel (13.8), camp (18.4), unpack (8.5)
- **Weak:** "Check in" reads as putting a bag on a belt. "Wait" leans on the clock. "Get on" and "get off" mirror each other.
- **Dropped:** Book (a screen), arrive and depart (= land, take off), cross, stay.
- **Commit:** 90d3f7d
- **Note:** One girl and one red suitcase, from packing to unpacking.

## Phone and computer (`actions/phone-and-computer/`)

- **Grid:** `watch-and-say-grid-phone-and-computer.gif`, 326.5 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** unlock (11.5), tap (13.9), swipe (12.0), scroll (13.5), zoom in (13.2), text (13.9), call (20.0), answer (24.8), hang up (12.9), take a selfie (23.1), charge (7.2), mute (13.9), type (17.3), click (13.4), drag (9.2), search (12.6), download (5.3), upload (5.4), delete (8.8), print (6.0)
- **Weak:** "Mute" shows a microphone. "Call" and "answer" are close as stills. "Upload" and "download" differ by the arrow.
- **Dropped:** Log in, save, copy, paste (they need letters), share (no plain sign).
- **Commit:** 4e02f3b

## Repair actions (`actions/repair-actions/`)

- **Grid:** `watch-and-say-grid-repair-actions.gif`, 545.2 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** measure (12.4), saw (12.8), sand (10.8), hammer (10.0), drill (10.5), screw in (10.2), unscrew (10.2), tighten (14.1), glue (14.1), tape (9.3), sew (18.5), patch (13.7), paint (9.6), plaster (10.7), weld (11.8), solder (25.6), oil (14.5), pump up (25.3), sharpen (8.6), replace (8.3)
- **Weak:** "Oil" could be "drip". "Plaster" is near "paint". "Solder" needs the trade.
- **Dropped:** Loosen (= unscrew), fix, mend, repair (the whole set), wire, clean.
- **Commit:** df8487d

## Action and result (`actions/action-and-result/`)

- **Grid:** `watch-and-say-grid-action-and-result.gif`, 444.3 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** drop (11.7), broken (13.1), prick (11.2), burst (13.6), heat (13.0), melted (14.7), pull (11.3), torn (12.5), push (14.1), fallen (10.2), bend (17.9), snapped (23.0), wash (18.3), clean (12.5), water (12.3), grown (12.5), light (8.7), burnt (8.5), hit (11.1), bent (6.2)
- **Weak:** "Heat" says "hot pan" until you see "melted" beside it. "Light" could be "match". "Hit" is near "hammer".
- **Dropped:** Stamp and crushed, freeze and frozen, open and opened.
- **Commit:** 99a4250
- **Note:** Ten pairs, side by side: the action, then the result, on the same thing in the same colours.

## Daily routine (`actions/daily-routine/`)

- **Grid:** `watch-and-say-grid-daily-routine.gif`, 442.6 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** wake up (28.9), get up (15.7), brush teeth (23.0), have a bath (20.3), get dressed (21.2), comb hair (32.7), pray (22.2), have breakfast (26.6), leave home (17.2), go to work (21.8), work (22.5), have lunch (25.3), come home (16.8), drink tea (22.0), go for a walk (20.8), cook dinner (30.1), wash up (29.1), watch TV (18.2), set the alarm (19.4), go to sleep (17.4)
- **Weak:** "Leave home" and "come home" mirror each other: the way, the light and the door tell them. "Have breakfast" and "have lunch" differ by the clock and the food. "Go to work" is a scooter and an office.
- **Dropped:** Do homework, do the laundry, read the news.
- **Commit:** f1c7503
- **Note:** One woman, one day: the clock and the light in the window move on from tile to tile.

## At the shop (`actions/at-the-shop/`)

- **Grid:** `watch-and-say-grid-at-the-shop.gif`, 567.4 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** open (17.2), browse (23.3), ask (25.1), compare (29.1), choose (13.0), try on (25.4), weigh (14.8), measure (13.9), bargain (27.5), push a trolley (31.2), queue (30.0), scan (12.6), pay (30.1), give change (14.1), pack (13.1), wrap (13.4), carry (17.4), deliver (18.7), return (26.0), close (15.3)
- **Weak:** "Browse" could be "look around". "Ask" leans on the bubbles. "Open" and "close" mirror each other: the sun and the moon tell them.
- **Dropped:** Refund (= return), help, stack the shelves.
- **Commit:** d4c8cc3
- **Note:** The same customer and the same shopkeeper throughout.

## Reply like a pro (`actions/reply-like-a-pro/`)

- **Grid:** `watch-and-say-grid-reply-like-a-pro.webp`, 76.0 KB, 4 x 5, 710 x 1064, still WebP, no seconds
- **Words (20), in the grid's own order, with each still's size in KB:** Thank you so much (17.7), No worries at all (22.0), Happy to help (19.3), Please come in (17.7), Bless you (16.1), Many happy returns (21.4), Congratulations to you both (39.5), Get well soon (23.5), Have a safe trip (24.7), Good luck with the exam (26.0), I am sorry to hear that (19.1), No more for me thank you (26.8), Yes please (22.2), Let me help you (22.0), After you (17.1), Please take my seat (20.0), Better luck next time (25.4), Nice to meet you too (23.5), Well done (28.2), Sleep well (20.5)
- **Weak:** "After you" could be "go in". "Happy to help" and "yes please" need someone to have spoken first.
- **Dropped:** One moment please, see you tomorrow, drive carefully (the moment is not clear).
- **Commit:** 90c8e95
- **Note:** **The first set whose label is a sentence.** See "Sentences as labels" above. The picture is what you see: a friend in front of you, your own arm in a yellow sleeve, and an empty bubble that says it is your turn to speak.

## Sounds (`actions/sounds/`)

- **Grid:** `watch-and-say-grid-sounds.gif`, 561.5 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** ring (11.5), whistle (19.2), creak (9.7), bang (14.5), knock (11.5), tick (15.5), click (11.8), beep (14.5), honk (18.1), crash (20.1), pop (14.5), sizzle (26.7), bark (15.9), roar (20.3), hiss (17.3), buzz (18.7), snore (16.5), clap (13.0), drip (13.0), boom (23.1)
- **Weak:** "Beep" is a microwave that is done. "Tick" shows the clock more than the word. "Creak" and "bang" are both a door, on purpose.
- **Dropped:** Squeak and crack (twenty were enough), splash (a liquid action).
- **Commit:** b4c350a
- **Note:** The orange marks are the sound, and they show only while it sounds. Arcs ring on; a jagged star is a sudden, hard sound.
