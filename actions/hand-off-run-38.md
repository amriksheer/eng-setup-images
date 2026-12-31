# Watch & say: hand-off, run 38

Eleven new sets, 173 tiles, 173 stills, on `claude/run-38`: the last five small-word grids and the six sets from the site's own content. Every size here was measured from the files on the branch; 1 KB is 1,024 bytes.

**Which came out smaller:**

- **BACK, OFF, IN and DOWN have twelve**, three across and four down, as UP and OUT have.
- **OVER has nine** (3 x 3), as ON has.
- **None of the five came out at none.**
- **Ways to look has sixteen** (4 x 4). The other five word sets have twenty.

**One choice to know about:** the phrases with a compass pack alone did not fill a grid. BACK had nine that pass, OFF, IN and DOWN five or six each, OVER four. The rest are phrases that also stand elsewhere in `content/` and pass the same test. Each grid says which is which: P has a pack, S has none.

Nothing from an earlier run changed: no set, picture, shared script or `manifest.json` entry.

| Title | Folder | Tiles | Kind | Seconds | Grid | Canvas | Size |
|---|---|---|---|---|---|---|---|
| BACK | `back` | 12 | motion | 3 | 3 x 4 | 536 x 768 | 313.0 KB |
| OFF | `off` | 12 | motion | 3 | 3 x 4 | 536 x 768 | 337.7 KB |
| IN | `in` | 12 | motion | 3 | 3 x 4 | 536 x 768 | 396.0 KB |
| DOWN | `down` | 12 | motion | 3 | 3 x 4 | 536 x 768 | 309.4 KB |
| OVER | `over` | 9 | motion | 3 | 3 x 3 | 536 x 592 | 216.1 KB |
| Ways to look | `ways-to-look` | 16 | motion | 3 | 4 x 4 | 710 x 768 | 436.0 KB |
| Containers and helpings | `containers-and-helpings` | 20 | still |  | 4 x 5 | 710 x 944 | 47.9 KB |
| Vegetables | `vegetables` | 20 | still |  | 4 x 5 | 710 x 944 | 49.3 KB |
| Everyday clothes | `everyday-clothes` | 20 | still |  | 4 x 5 | 710 x 944 | 45.0 KB |
| Verbs of putting | `verbs-of-putting` | 20 | motion | 3 | 4 x 5 | 710 x 944 | 413.8 KB |
| Road and traffic | `road-and-traffic` | 20 | still |  | 4 x 5 | 710 x 944 | 62.9 KB |

All eleven grids together are 2.6 MB. "Ways to look" and "Verbs of putting" are under the 500 KB that the plan expects of a motion set, because less of the picture moves; they have the same 30 frames and 3.00 seconds.

## To register them

- `grid` is `actions/<folder>/watch-and-say-grid-<folder>.gif`, or `.webp` for the four stills. `seconds` is 3 for a motion set, and a still takes none.
- `still` is `actions/<folder>/01-<folder>-<word>.webp`: lower case, spaces as hyphens (`T-shirt` is `t-shirt`). Every tile has one, 960 x 960.
- Copy the words from the lists here: they are in the grid's own order.
- The set ids and the Gurmukhi titles are not chosen here.
- The content checker gave 0 errors and 0 warnings on a throwaway copy of `eng-setup` with these eleven sets added and `tools/sync-images.js` run.

## Not done here

`look up` to `bring up` and `fill out` to `set out` wait until UP and OUT are touched: this job may not change a set already drawn.

`actions/more_props.py` is new: the dotted ways, the dog, the car and the house that these sets share. The drawing scripts need it, the site does not.

# The eleven sets

## BACK (`actions/back/`)

- **Grid:** `watch-and-say-grid-back.gif`, 313.0 KB, 3 x 4, 536 x 768, GIF, 30 frames, 3.00 s loop
- **Words (12), in the grid's own order, with each still's size in KB:** come back (15.5), give back (22.4), take back (16.9), put back (11.1), bring back (21.1), get back (16.5), turn back (17.9), look back (18.0), step back (11.4), hold back (20.4), call back (23.9), bounce back (12.0)
- **From:** P: come, give, take, put, bring, get, turn, hold, call. S: look, step, bounce.
- **Weak:** "Call back": two people on the phone, and only the missed call and the arrow say "back". "Get back" needs the ball that comes over the wall. "Hold back" could be "pull". "Bounce back" is a toy that swings up again, while the site's own page means getting well again.
- **Dropped:** Push back and set back (a later day lies ahead, not back), roll back (an old version cannot be shown without its number), have back (the same picture as get back).
- **Commit:** 5fbcb4b
- **Note:** The dotted way that goes out and comes back is the sign of this grid.

## OFF (`actions/off/`)

- **Grid:** `watch-and-say-grid-off.gif`, 337.7 KB, 3 x 4, 536 x 768, GIF, 30 frames, 3.00 s loop
- **Words (12), in the grid's own order, with each still's size in KB:** get off (17.6), take off (14.9), fall off (13.5), turn off (6.2), switch off (24.0), give off (19.1), set off (21.4), drop off (16.5), run off (15.0), cut off (14.1), shake off (19.5), keep off (20.3)
- **From:** P: get, take, fall, turn, give, set. S: switch, drop, run, cut, shake, keep.
- **Weak:** "Turn off" and "switch off" are twins, as "turn on" and "switch on" are. "Drop off" as a still is a child who waves to a car. "Give off" could be "warm". "Keep off" is a no-entry sign on the grass.
- **Dropped:** Call off, put off, tell off, let off, show off, hold off, leave off, go off: the picture is only cancel, later, scold or ring, and the "off" is gone.
- **Commit:** 24756e6
- **Note:** Get, take, turn and switch undo the tiles of ON (the same bus, cap, lamp and fan).

## IN (`actions/in/`)

- **Grid:** `watch-and-say-grid-in.gif`, 396.0 KB, 3 x 4, 536 x 768, GIF, 30 frames, 3.00 s loop
- **Words (12), in the grid's own order, with each still's size in KB:** get in (20.0), come in (19.0), let in (19.4), put in (14.8), plug in (16.7), fill in (14.7), bring in (18.1), move in (19.0), hand in (15.4), fit in (10.5), join in (30.2), stay in (17.2)
- **From:** P: get, let, bring, fill, hand. S: come, put, plug, move, fit, join, stay.
- **Weak:** "Put in" could be "save". "Stay in" needs the rain outside. "Let in" and "come in" are neighbours (a dog in the rain, a visitor). "Hand in" as a still is a pupil with a sheet of paper.
- **Dropped:** Give in, take in, call in, roll in, get caught in, keep in touch, check in (only a hotel desk), and "in" with a time, a language or a colour.
- **Commit:** d7a98a2
- **Note:** "Fill in" is a hole in the ground, not the form of the site's page: "fill out" as a form already read as "write" in OUT.

## DOWN (`actions/down/`)

- **Grid:** `watch-and-say-grid-down.gif`, 309.4 KB, 3 x 4, 536 x 768, GIF, 30 frames, 3.00 s loop
- **Words (12), in the grid's own order, with each still's size in KB:** go down (14.5), come down (23.8), fall down (12.9), sit down (14.7), lie down (13.4), put down (15.0), take down (14.5), cut down (14.9), knock down (15.0), turn down (11.4), bring down (17.7), die down (13.0)
- **From:** P: go, fall, put, take, turn, bring. S: come, sit, lie, cut, knock, die.
- **Weak:** "Turn down" and "die down" need the movement: as stills they are a loudspeaker with bars and a fire. "Bring down" is the fever, the site's own meaning, and could read as "get better". "Come down" and "go down" differ by the ladder and the call.
- **Dropped:** Let down, break down, come down with, write down, calm down, shut down, keep down (the picture is only sad, broken, ill or write); the sun goes down (the same words as the stairs).
- **Commit:** 3088ace

## OVER (`actions/over/`)

- **Grid:** `watch-and-say-grid-over.gif`, 216.1 KB, 3 x 3, 536 x 592, GIF, 30 frames, 3.00 s loop
- **Words (9), in the grid's own order, with each still's size in KB:** jump over (13.6), trip over (13.2), fall over (14.1), knock over (15.8), boil over (12.3), cover over (18.5), hand over (25.4), come over (19.2), pull over (10.6)
- **From:** P: fall, cover, hand, come (with ask over and have over). S: jump, trip, knock, boil, pull.
- **Weak:** "Hand over" could be "give". "Come over" has small figures. "Cover over" is a sheet and a car. "Pull over" is seen from above.
- **Dropped:** Get over, go over, look over, take over, run over, start over, think over, and "over" with a number or a time: the picture is only well again, read, late or again.
- **Commit:** 4e3b741
- **Note:** **Nine tiles, 3 x 3.** Only four phrases with a pack pass, so twelve would have been padding. Without the five phrases from other pages there would be no grid.

## Ways to look (`actions/ways-to-look/`)

- **Grid:** `watch-and-say-grid-ways-to-look.gif`, 436.0 KB, 4 x 4, 710 x 768, GIF, 30 frames, 3.00 s loop
- **Words (16), in the grid's own order, with each still's size in KB:** look (22.3), watch (15.0), stare (25.7), glance (23.9), gaze (18.0), glare (18.6), squint (25.4), peep (15.5), peer (20.8), scan (23.3), spot (24.3), search (19.7), browse (16.9), skim (28.2), inspect (29.3), observe (24.9)
- **Weak:** "Look" is the plain verb. "Glance" needs the movement. "Peer" could be a mirror. "Squint" leans on the sun, "observe" on the field glasses, "skim" on the orange line.
- **Dropped:** Notice (the same picture as spot). Also not used: examine (= inspect), see, view.
- **Commit:** 1e0995a
- **Note:** **Sixteen tiles, 4 x 4.** One girl in every tile, so only the way she looks changes. "Observe" is added to the list asked for.

## Containers and helpings (`actions/containers-and-helpings/`)

- **Grid:** `watch-and-say-grid-containers-and-helpings.webp`, 47.9 KB, 4 x 5, 710 x 944, still WebP, no seconds
- **Words (20), in the grid's own order, with each still's size in KB:** a bottle of (7.2), a glass of (4.6), a cup of (13.9), a carton of (6.7), a jar of (10.4), a tin of (15.6), a packet of (16.4), a box of (13.0), a bag of (12.5), a bowl of (13.2), a plate of (10.1), a spoon of (9.3), a loaf of (7.9), a slice of (19.4), a bar of (26.3), a bunch of (18.8), a pinch of (14.2), a handful of (16.8), a drop of (8.2), a pile of (7.7)
- **Weak:** "A carton of" reads as "milk", "a bag of" as "rice", "a drop of" could be oil or medicine.
- **Dropped:** None of the twelve asked for. Not used: a piece of (= a slice of), a pair of.
- **Commit:** 9c50e32
- **Note:** Every label is "a ... of", as in the list asked for. Added to the twelve: glass, carton, box, bag, plate, handful, drop, pile. "A bunch of" uses the grapes of `fruits-1`.

## Vegetables (`actions/vegetables/`)

- **Grid:** `watch-and-say-grid-vegetables.webp`, 49.3 KB, 4 x 5, 710 x 944, still WebP, no seconds
- **Words (20), in the grid's own order, with each still's size in KB:** potato (9.8), onion (14.4), tomato (14.6), carrot (12.3), cauliflower (16.5), cabbage (15.2), peas (17.8), okra (22.8), brinjal (10.8), spinach (23.2), radish (12.0), cucumber (21.2), capsicum (10.7), green chilli (13.5), garlic (10.7), ginger (11.7), pumpkin (18.2), beetroot (24.9), bitter gourd (19.0), sweetcorn (17.9)
- **Weak:** "Garlic" is near an onion by its shape, "green chilli" near okra.
- **Dropped:** None worth naming.
- **Commit:** 2307c8f
- **Note:** The words are the ones used in India: brinjal, okra, capsicum, green chilli, sweetcorn.

## Everyday clothes (`actions/everyday-clothes/`)

- **Grid:** `watch-and-say-grid-everyday-clothes.webp`, 45.0 KB, 4 x 5, 710 x 944, still WebP, no seconds
- **Words (20), in the grid's own order, with each still's size in KB:** shirt (9.9), T-shirt (10.8), vest (5.1), jacket (13.7), trousers (6.6), jeans (12.4), shorts (10.4), pyjamas (14.7), kurta (14.7), salwar (14.6), dupatta (16.8), saree (15.7), skirt (12.7), dress (14.5), turban (20.1), cap (11.6), tie (13.9), belt (16.5), shoes (8.5), sandals (18.2)
- **Weak:** "Dupatta" could be "shawl", "sandals" could be "slippers", "salwar" is any loose trousers without its kurta. "Trousers" and "jeans" differ by colour and stitching.
- **Dropped:** None of the sixteen asked for.
- **Commit:** 7562276
- **Note:** Saree, dupatta and turban are on a person. Added: T-shirt, jeans, shorts, turban. The site's pages write "sari"; the label is "saree", as in the job.

## Verbs of putting (`actions/verbs-of-putting/`)

- **Grid:** `watch-and-say-grid-verbs-of-putting.gif`, 413.8 KB, 4 x 5, 710 x 944, GIF, 30 frames, 3.00 s loop
- **Words (20), in the grid's own order, with each still's size in KB:** put (8.4), place (15.7), lay (10.7), set (10.9), hang (12.9), stick (11.5), lean (18.9), insert (10.0), stack (6.9), pile (12.5), spread (18.1), fold (8.6), wrap (10.1), tie (23.4), pack (8.9), load (11.5), plant (11.7), bury (13.1), hide (15.1), post (9.4)
- **Weak:** "Put" is the plain verb, a cup on a table. "Place" could be "decorate", "lay" could be "build", "set" reads as "set the table". "Pile" as a still is a heap of clothes.
- **Dropped:** None of the sixteen asked for. Not used: drop, cover, pin, attach.
- **Commit:** f4750f1
- **Note:** The same hands in every tile but bury (a dog), hide (two people) and pile (no hands). Added: lean, pack, load, plant.

## Road and traffic (`actions/road-and-traffic/`)

- **Grid:** `watch-and-say-grid-road-and-traffic.webp`, 62.9 KB, 4 x 5, 710 x 944, still WebP, no seconds
- **Words (20), in the grid's own order, with each still's size in KB:** traffic light (11.1), zebra crossing (11.9), pavement (18.7), kerb (16.1), lane (9.5), junction (18.6), roundabout (22.0), flyover (17.9), speed bump (13.8), pothole (11.0), signboard (8.5), petrol pump (11.7), bus stop (14.4), traffic jam (26.8), level crossing (18.2), footbridge (23.9), streetlight (12.4), tunnel (14.6), toll booth (17.6), traffic cone (10.2)
- **Weak:** "Kerb" leans on its arrow and "lane" on its colour. "Footbridge" is near "flyover", "toll booth" near "level crossing" by its barrier.
- **Dropped:** None of the twelve asked for.
- **Commit:** 84ea545
- **Note:** Traffic keeps to the left. Added: bus stop, traffic jam, level crossing, footbridge, streetlight, tunnel, toll booth, traffic cone.
