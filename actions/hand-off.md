# Watch & say: hand-off

The owner's nineteen kinds, which are 21 sets because fruits and jobs are split: 412 stills. Drawn in run 35, five sets redrawn in run 36 on `claude/run-36`. Every size here was measured from the files on the branch; 1 KB is 1,024 bytes.

## Run 36 in short

**Step 1, thirteen tiles redrawn, every word kept.** Nothing to register: the grids keep their paths and their words.

| Set | Redrawn | Grid before | Grid now |
|---|---|---|---|
| `baby-animals` | calf, kid, lamb, foal, duckling, cygnet, owlet | 47.0 KB | 49.2 KB |
| `weather` | windy | 589.9 KB | 588.5 KB |
| `bathroom` | mug | 43.0 KB | 44.1 KB |
| `jobs-2` | chemist, clerk, receptionist | 62.5 KB | 64.8 KB |
| `direction-words` | forward | 497.7 KB | see step 2 |

**Step 2, the one word change.** `direction-words` loses around, up, down, across and through and gains anticlockwise: 16 tiles, 710 x 768, 406.5 KB. The five old stills are deleted and `01-direction-words-anticlockwise.webp` is new. So `as-direction` in eng-setup's `content/action-sets.js` has to be registered again after the merge. The order of the tiles is new as well:

> left, right, straight on, sideways, forward, backward, upstairs, downstairs, clockwise, anticlockwise, uphill, downhill, inside, outside, past, away

All other stills in the five sets are the same files, byte for byte.

# The five sets of run 36

## Baby animals (`actions/baby-animals/`)

- **Grid:** `watch-and-say-grid-baby-animals.webp`, 49.2 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** puppy (15.7), kitten (19.4), bunny (9.2), chick (13.1), calf (18.1), kid (19.1), lamb (14.0), foal (17.2), piglet (9.9), duckling (11.9), cygnet (9.3), owlet (21.0), cub (13.9), fawn (13.7), joey (14.9), tadpole (15.0), caterpillar (17.1), baby elephant (14.2), baby monkey (19.1), baby turtle (11.7)
- **Do not read, or weak:** None of the seven reads as the grown animal now. "Cygnet" is a grey chick beside a swan, so it needs the swan to be known. "Fawn", "piglet" and "baby elephant" still stand alone and were not in the list.
- **Dropped:** Gosling (looks like duckling), infant.
- **Redrawn in run 36:** fd54c1e
- **Note:** Calf, kid, lamb, foal, duckling, cygnet and owlet now have the grown animal behind them. The grown one is paler, because two equal animals read as "cow", not "calf".

## Weather (`actions/weather/`)

- **Grid:** `watch-and-say-grid-weather.gif`, 588.5 KB, 710 x 944, GIF, 30 frames, 3.00 s
- **Words (20), with each still's size in KB:** sunny (10.5), cloudy (12.2), breeze (10.3), windy (18.5), drizzle (9.1), rain (15.0), downpour (21.0), hail (11.1), lightning (8.4), storm (17.5), snow (15.7), fog (7.8), hot (27.3), cold (22.7), sunrise (15.0), sunset (6.4), rainbow (17.7), flood (14.1), dust storm (6.6), tornado (13.4)
- **Do not read, or weak:** "Storm" needs its flash. "Drizzle" and "rain" differ only in the size of the drops. "Breeze" still reads as a washing line first; it now sits beside a much stronger "windy".
- **Dropped:** Thunder (a sound), humid.
- **Redrawn in run 36:** 40790a1
- **Note:** Only "windy" is redrawn: the palm is bent over, a hat leaves its owner's head and flies out of the picture. Its loop is now 3 seconds, not 1.5.

## Bathroom (`actions/bathroom/`)

- **Grid:** `watch-and-say-grid-bathroom.webp`, 44.1 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** tap (5.0), bucket (12.5), mug (23.8), soap (11.9), shampoo (8.8), towel (6.2), toothbrush (10.8), toothpaste (8.8), mirror (16.6), comb (33.7), washbasin (6.9), shower (16.2), toilet (11.8), toilet paper (5.2), bathtub (8.7), geyser (5.8), razor (13.1), nail cutter (10.8), bath mat (11.3), slippers (20.5)
- **Do not read, or weak:** None. "Mug" now pours water into a bucket, so it is the bathing mug and not a tea mug.
- **Dropped:** None.
- **Redrawn in run 36:** 5e5fb8a
- **Note:** Only "mug" is redrawn. "Geyser" is the Indian English word for a water heater.

## Jobs 2 (`actions/jobs-2/`)

- **Grid:** `watch-and-say-grid-jobs-2.webp`, 64.8 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** dentist (17.3), chemist (25.8), vet (23.2), judge (18.4), clerk (26.8), cashier (18.3), receptionist (23.0), waiter (18.2), baker (17.7), potter (18.1), cobbler (22.7), builder (20.0), fisherman (23.0), pilot (24.8), firefighter (21.8), photographer (16.7), singer (22.7), porter (18.7), florist (25.3), vegetable seller (22.9)
- **Do not read, or weak:** None fail. "Clerk" reads as "office worker", which is what a clerk is. "Receptionist" is a hotel one, and it is the busiest tile of the three.
- **Dropped:** Guard (looks like police officer), priest, lawyer (looks like judge), accountant (looks like clerk).
- **Redrawn in run 36:** df74906
- **Note:** The three desk jobs could be told apart, so all three are redrawn. Chemist: medicine shelves, a green cross, a bottle and a strip of tablets. Clerk: drawers of files, piles of files, a register and a pen. Receptionist: the front desk from the guest's side, room keys, a phone, a bell and a suitcase.

## Direction words (`actions/direction-words/`)

- **Grid:** `watch-and-say-grid-direction-words.gif`, 406.5 KB, 710 x 768, GIF, 30 frames, 3.00 s
- **Words (16), with each still's size in KB:** left (14.4), right (14.2), straight on (13.8), sideways (17.8), forward (25.6), backward (13.2), upstairs (7.8), downstairs (7.6), clockwise (25.9), anticlockwise (25.5), uphill (16.1), downhill (15.1), inside (17.9), outside (18.4), past (15.7), away (6.4)
- **Do not read, or weak:** "Away" needs the movement: in the still the bus is small and far off. "Clockwise" and "anticlockwise" are the same clock, so the arrows and the red hand carry the word; the rims are blue and orange. "Forward" reads as "one steps forward", in the loop and in the still.
- **Dropped:** Around, up, down, across, through ("Which way?" has them). From run 35: north, south, east, west, because a compass needs letters in the art.
- **Redrawn in run 36:** step 1 7a8e0ed, step 2 11c2755
- **Note:** Step 1 redrew "forward". Step 2 changed the words. The order changed too, so that pairs stand side by side. The other 14 stills are the same files as before.

# The sixteen sets run 36 did not touch

## Hand actions (`actions/hand-actions/`)

- **Grid:** `watch-and-say-grid-hand-actions.gif`, 610.8 KB, 710 x 944, GIF, 30 frames, 3.00 s
- **Words (20), with each still's size in KB:** grab (12.7), hold (17.1), drop (9.6), pick (17.3), push (10.8), pull (17.1), lift (11.0), press (13.5), throw (14.2), catch (13.2), clap (14.8), wave (15.9), point (11.5), knock (10.0), pinch (12.6), squeeze (12.5), wring (17.4), tear (16.2), scratch (21.2), shake hands (10.2)
- **Do not read, or weak:** None fail. "Hold" and "point" move very little.
- **Dropped:** None.
- **Commit:** 3dfbd4e (run 35)
- **Note:** The 12 tiles from `hand/` plus 8 new: pick, press, throw, catch, knock, wring, tear, scratch.

## Ways to walk (`actions/ways-to-walk/`)

- **Grid:** `watch-and-say-grid-ways-to-walk.gif`, 577.0 KB, 710 x 768, GIF, 30 frames, 3.00 s
- **Words (16), with each still's size in KB:** walk (12.7), stroll (13.8), stride (13.7), hurry (14.4), march (21.5), stomp (11.8), tiptoe (15.2), sneak (14.8), shuffle (13.8), limp (13.8), stagger (13.8), toddle (12.9), pace (15.6), hike (17.9), wade (15.0), stumble (13.4)
- **Do not read, or weak:** "Hurry" could be "run". "Stroll" and "stride" sit close to "walk". "Limp" and "stagger" need the movement.
- **Dropped:** None.
- **Commit:** 3873e5c, then bf87f1d (run 35)
- **Note:** The first push was 739 KB, over the limit. The second commit brings it to 577 KB.

## Face actions (`actions/face-actions/`)

- **Grid:** `watch-and-say-grid-face-actions.gif`, 599.0 KB, 710 x 944, GIF, 30 frames, 3.00 s
- **Words (20), with each still's size in KB:** smile (20.1), laugh (15.6), cry (17.6), frown (15.6), wink (17.6), blink (14.6), yawn (16.1), gasp (16.9), nod (16.8), shake head (16.1), sneeze (16.5), cough (14.7), blow (18.6), sip (17.0), bite (17.2), lick (19.2), kiss (22.6), sniff (18.7), whisper (25.4), shout (19.3)
- **Do not read, or weak:** "Gasp" reads as "surprised". "Nod" leans on its arrow. The stills of "blink" and "shake head" need the movement.
- **Dropped:** None.
- **Commit:** 36fb01e, then 8ad310d (run 35)
- **Note:** The second commit adds colours, because the tears had turned grey.

## Body movements (`actions/body-movements/`)

- **Grid:** `watch-and-say-grid-body-movements.gif`, 629.7 KB, 710 x 944, GIF, 30 frames, 3.00 s
- **Words (20), with each still's size in KB:** jump (12.7), hop (13.1), kick (15.7), dance (16.0), stretch (13.2), bend (8.5), bow (8.7), shrug (18.4), sit (11.6), stand up (12.3), lie down (9.1), kneel (11.7), squat (10.3), lean (10.8), reach (10.0), climb (12.8), crawl (11.3), duck (11.4), balance (11.9), fall (11.6)
- **Do not read, or weak:** "Lean" is weak. "Sit" and "stand up" need their arrows. The still of "duck" could be a crouch.
- **Dropped:** None.
- **Commit:** a6aab06 (run 35)
- **Note:** The 12 tiles from `body/` plus 8 new: hop, kick, dance, bow, shrug, duck, balance, fall.

## Ways to move (`actions/ways-to-move/`)

- **Grid:** `watch-and-say-grid-ways-to-move.gif`, 604.9 KB, 710 x 944, GIF, 30 frames, 3.00 s
- **Words (20), with each still's size in KB:** run (15.9), skip (14.4), leap (12.5), gallop (16.7), swim (14.5), dive (7.7), float (8.4), sink (8.0), slide (15.6), swing (17.6), ride (27.2), drive (18.9), row (14.0), sail (15.7), fly (8.4), glide (10.8), bounce (6.5), roll (13.3), spin (12.6), slither (19.3)
- **Do not read, or weak:** "Float", "sail" and "row" look close to each other, and so do "fly" and "glide". "Run" is close to "hurry" in ways to walk.
- **Dropped:** None.
- **Commit:** 718a44f (run 35)

## Geography (`actions/geography/`)

- **Grid:** `watch-and-say-grid-geography.webp`, 49.2 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** mountain (9.5), hill (6.2), valley (13.5), volcano (13.7), cliff (8.6), cave (9.5), desert (9.4), oasis (25.7), forest (15.4), field (50.0), river (14.7), waterfall (7.7), lake (15.3), canal (12.0), dam (12.1), sea (7.4), beach (15.0), island (18.1), iceberg (9.0), village (16.8)
- **Do not read, or weak:** "Canal" is close to "river".
- **Dropped:** Ocean (same picture as sea), plain, plateau, delta.
- **Commit:** c1e8243 (run 35)

## Tools (`actions/tools/`)

- **Grid:** `watch-and-say-grid-tools.webp`, 38.8 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** hammer (9.4), nail (5.4), screwdriver (8.5), screw (9.7), spanner (8.8), pliers (10.4), saw (10.5), drill (7.2), axe (9.4), chisel (6.9), tape measure (13.7), scissors (12.2), ladder (17.9), torch (9.6), paintbrush (11.9), paint roller (4.4), spade (8.7), rake (12.3), sickle (7.9), wheelbarrow (14.2)
- **Do not read, or weak:** All read. "Nail" and "screw" are thin.
- **Dropped:** Toolbox, pickaxe.
- **Commit:** e07e3c9 (run 35)

## Fruits 1 (`actions/fruits-1/`)

- **Grid:** `watch-and-say-grid-fruits-1.webp`, 51.9 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** mango (11.6), banana (17.7), apple (12.4), orange (21.5), grapes (18.8), guava (16.4), papaya (18.6), pineapple (23.9), watermelon (19.3), pomegranate (21.4), coconut (20.0), lemon (14.9), pear (9.5), cherry (16.6), strawberry (15.5), litchi (20.2), plum (17.3), peach (13.5), kiwi (18.7), fig (21.5)
- **Do not read, or weak:** All read. The round fruits have a cut half beside them.
- **Dropped:** None.
- **Commit:** 4d42979 (run 35)

## Fruits 2 (`actions/fruits-2/`)

- **Grid:** `watch-and-say-grid-fruits-2.webp`, 60.9 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** muskmelon (21.2), custard apple (29.8), jackfruit (38.3), sweet lime (18.0), dates (24.5), jamun (23.7), chikoo (16.5), tamarind (15.4), gooseberry (20.3), wood apple (22.5), apricot (15.7), olive (21.1), star fruit (18.7), dragon fruit (29.7), passion fruit (25.9), avocado (16.5), mulberry (25.9), blackberry (12.8), raspberry (13.3), blueberry (14.8)
- **Do not read, or weak:** "Blackberry", "raspberry" and "mulberry" differ only in colour and shape. "Dates" could be nuts.
- **Dropped:** None.
- **Commit:** 03ab696 (run 35)

## Jobs 1 (`actions/jobs-1/`)

- **Grid:** `watch-and-say-grid-jobs-1.webp`, 62.0 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** doctor (22.7), nurse (17.5), teacher (26.2), farmer (37.4), driver (19.4), cook (19.7), tailor (21.9), barber (24.4), carpenter (21.9), plumber (20.1), electrician (19.2), painter (17.2), mechanic (24.1), postman (20.1), police officer (18.7), soldier (15.9), shopkeeper (22.1), milkman (16.2), gardener (20.5), cleaner (23.5)
- **Do not read, or weak:** All read. "Shopkeeper" and "milkman" lean on the things around them.
- **Dropped:** None.
- **Commit:** 999383f (run 35)

## Space (`actions/space/`)

- **Grid:** `watch-and-say-grid-space.webp`, 60.7 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** sun (26.0), star (15.2), Earth (13.0), Mars (13.1), Jupiter (12.2), Saturn (21.8), full moon (13.5), half moon (8.5), crescent moon (11.8), eclipse (25.8), solar system (34.8), galaxy (25.8), constellation (15.4), comet (13.4), meteor (17.3), telescope (16.7), rocket (15.1), satellite (20.1), astronaut (17.4), space station (42.1)
- **Do not read, or weak:** "Mars" and "Jupiter" read only if you know the planets.
- **Dropped:** Black hole, crater, rover.
- **Commit:** d7d41d8 (run 35)

## Kitchen utensils (`actions/kitchen-utensils/`)

- **Grid:** `watch-and-say-grid-kitchen-utensils.webp`, 41.1 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** plate (22.0), bowl (12.2), glass (8.1), cup (15.2), spoon (8.6), fork (10.9), knife (7.2), jug (9.2), frying pan (16.4), pot (7.9), pressure cooker (6.3), kettle (13.5), ladle (8.5), spatula (11.8), tongs (8.4), rolling pin (11.7), grater (14.6), peeler (9.3), strainer (17.5), chopping board (9.7)
- **Do not read, or weak:** All read. "Strainer" could be a colander.
- **Dropped:** Whisk, mortar and pestle, lunch box.
- **Commit:** 025ce0a (run 35)

## Winter (`actions/winter/`)

- **Grid:** `watch-and-say-grid-winter.webp`, 51.5 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** sweater (19.1), coat (15.5), shawl (27.6), scarf (17.6), gloves (23.8), woolly hat (12.7), earmuffs (11.1), socks (9.7), boots (8.6), blanket (8.3), heater (15.9), bonfire (14.7), hot water bottle (7.1), tea (9.2), soup (15.1), peanuts (18.3), snowflake (23.0), snowman (16.6), icicles (14.8), sledge (8.0)
- **Do not read, or weak:** "Tea" and "soup" read as food, and only the steam says winter. "Blanket" is a folded pile.
- **Dropped:** Mittens (same as gloves), quilt (same as blanket).
- **Commit:** 077ef5b (run 35)

## Body parts (`actions/body-parts/`)

- **Grid:** `watch-and-say-grid-body-parts.webp`, 44.2 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** hair (16.7), eye (20.5), ear (8.2), nose (10.8), lips (9.5), teeth (15.3), tongue (9.4), neck (23.0), shoulder (21.9), arm (13.5), elbow (21.7), hand (7.6), finger (13.7), thumb (16.1), back (10.6), stomach (15.5), leg (7.3), knee (15.2), foot (5.8), toes (21.8)
- **Do not read, or weak:** "Arm" could be "hand". Neck, shoulder, elbow, finger, thumb, knee and toes need a red and white ring to show which part is meant.
- **Dropped:** None.
- **Commit:** 7359f82 (run 35)

## Hospital (`actions/hospital/`)

- **Grid:** `watch-and-say-grid-hospital.webp`, 46.1 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** hospital (7.3), ambulance (12.2), bed (6.2), wheelchair (22.7), stretcher (10.5), crutches (13.5), stethoscope (10.7), thermometer (12.2), injection (11.4), drip (8.6), tablets (16.4), syrup (8.3), ointment (9.3), bandage (15.9), plaster (9.2), cast (12.9), mask (10.3), X-ray (18.3), oxygen cylinder (11.6), first aid box (8.9)
- **Do not read, or weak:** "Bed" could be any bed. "Cast" is close to "bandage". "Oxygen cylinder" is weak.
- **Dropped:** None.
- **Commit:** a9f7ca8 (run 35)

## Animal group names (`actions/animal-groups/`)

- **Grid:** `watch-and-say-grid-animal-groups.webp`, 83.8 KB, 710 x 944, still WebP
- **Words (20), with each still's size in KB:** herd of cows (18.4), flock of sheep (17.5), herd of elephants (13.6), caravan of camels (15.2), team of horses (21.5), pack of wolves (16.4), pride of lions (17.0), troop of monkeys (42.0), litter of puppies (36.5), brood of chicks (22.7), flock of birds (23.7), gaggle of geese (16.4), murder of crows (22.6), parliament of owls (57.2), school of fish (32.9), pod of dolphins (16.9), swarm of bees (38.0), army of ants (40.4), army of frogs (39.0), tower of giraffes (22.0)
- **Do not read, or weak:** As group words, none of the 20 reads without its label. The picture shows many cows, but cannot say "herd". "Murder", "parliament" and "tower" are also rare in everyday talk.
- **Dropped:** None.
- **Commit:** d7c6346 (run 35)
- **Note:** The weakest set of the run against your test.

Still files are named `01-<set>-<word>.webp`, all 960 x 960.
