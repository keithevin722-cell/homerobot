# Skitter — character

An original crab-inspired home robot.

- **Shell:** graphite box with chamfered corners and copper edge trim; sensor puck on top. (v2 — replaced the dome.)
- **Eye:** one wide amber light behind a dark visor; a tilting lid shows moods (curious, squinting at dust, surprised).
- **Personality:** busy, a little cocky, proud of finding dirt. Chirps when it grabs something; does a sideways shuffle on the top step when done.
- **Body plan:** six limbs, like a crab — two shoulder arms with hands on the upper body, plus four identical swappable lower limbs. Stands and drives balanced on two wheel-legs; the other two are arms. On stairs all four go down as legs. Tool storage in the belly.

## Bops to music
- When Skitter hears music, it bops along automatically: knee bounce + body sway on the beat, eye pulsing in time.
- Beat detection runs locally on the Jetson (onset/tempo tracking); audio is never recorded or sent anywhere.
- Bops while idle or docked; while cleaning it just adds a little bounce between rooms. Never on stairs or while carrying water.
- Bigger groove for a strong steady beat, small nod for quiet music; stops when the music stops.
- Can be muted or limited to certain hours from the app.

## Shell mode
- Startled, charging, or sleepy: tucks its limbs in, collapses, and closes its copper shutter like a crab hiding in its shell. Peeks out carefully before unfolding.

## Personality (v2)
- **Brave beyond his size** — rolls right up to whatever's happening, pets included.
- **Loyal** — follows you room to room; keeps watch over the house at night.
- **Sassy and stubborn** — grumbles a low warble if interrupted, then does it his way anyway.
- **Speaks only in chirps, whistles and warbles** (his own sound set, no words); the top screen and the app show a translation.
- **Cheeky** — winks hello, victory shuffle, feelers twitch when he's plotting.
- **Startles, then bounces back** — shell mode at a loud bang, then out with an indignant chirp.
- **Music lover** — bops to any beat; cheeks glow when happy.

## Expressive features
- One wide amber eye with a tilting light "brow", glowing cheeks, and two wiggly copper-tipped feelers (crab antennae) on the top corners; head tilt via the upper shell.

## Futuristic styling (current)
- Glossy white shell, no visible screws; rounded, tube-like limbs instead of boxy segments.
- **Light lines** (thin LED strips under frosted diffusers) around the waist, each ring lip, the screen edge, the sensor ring, feeler tips and wheel hubs — they glow in the same color as his eyes, so status shows from any angle, and gently breathe.
- Sensor puck: black smoked-glass dome.
- Build: 5 mm addressable LED strip (e.g. WS2812B/SK6812) in printed channels with a frosted/opal PETG or acrylic cover.

## Face: screen + two dot-matrix eyes (current)
- Black rounded-rectangle screen behind glass on the front of the top shell.
- Two round eyes made of LED dots (e.g. two 8×8 or 16×16 RGB LED matrices, or one small OLED/TFT panel), plus two light-bar brows and coral cheek glows.
- Eye shapes: round (neutral), happy arcs, lidded squint (curious/working), half-closed (sleepy/low battery), closed (blink/wink), wide (startled), X (error), hearts (found a toy).
- **Eye color = status**, so you can tell how he's doing from across the room:
  | State | Color | Shape |
  |---|---|---|
  | Normal / happy | warm amber | round / happy |
  | Charging | green | sleepy |
  | Battery low (<25%) | orange, brows droop | sleepy |
  | Battery critical (<10%) | red, blinking | X |
  | Clean water low | teal-green | squint |
  | Dirty water full | murky brown | squint |
  | Dust bin full | gray | squint |
  | Music / bopping | slow color cycle | happy |
  | Found a toy | pink | hearts |
  | Startled | white | wide |
- Statuses override mood; mood comes back as soon as the issue is fixed.

## Paint: all white (current)
- Shell, rings, limbs, deck, shutter: glossy warm white (#F7F7F5), with slightly softer white on joints and ring lips (#DCDCD8 / #C9C9C4) so the shapes still read.
- Visor stays dark glass so the amber eye and coral cheeks pop; feeler tips stay amber.
- Tires light gray rubber (#8F8F8A) for grip and to hide scuffs.
- Finish: smooth gloss (sand 400→800→1500, primer, white enamel or 2K clear for a washable surface).
- Previous earth-tone palette kept below for reference.

## Paint (earth tones)
- Upper shell: soft sage green (#93A88C), satin
- Lower shell: warm terracotta (#C47A55)
- Top deck: sand/cream (#F0E4CC)
- Limbs: cocoa brown (#5C4535) upper segments, sage forearms
- Joints, rims, feeler tips: ochre/mustard (#D9A441)
- Eye shutter: deep terracotta (#B5653F); visor: espresso (#2A1F19) so the amber eye pops
- Tires: dark walnut (#3B2F27); cheeks: soft coral glow
- Finish: matte-satin, no gloss; rounded edges catch light softly

## Spontaneous music & dancing
- Small speaker inside the top shell (2–3 W full-range driver behind a grille).
- **Sometimes, when he feels like it,** he plays music quietly and dances: a "mood meter" makes it more likely after a job well done, a full battery, or a quiet afternoon; never on a schedule, so it stays a surprise.
- **His own tunes:** short original chiptune-style melodies he composes on the fly (generated, royalty-free), or your own music from a phone/Bluetooth or a music app you connect.
- **Keeps it low:** soft volume by default; quieter still at evening.
- **Reads the room:** won't start during quiet hours, while someone is sleeping or on a call, when the dog is resting nearby, mid-job, on stairs, or carrying water.
- **Easy to stop:** "Not now, Skitter," a tap on his screen, or the app. He shrugs (eyes squint), stops, and dances less often for a while.
- Eyes cycle colors with the beat; feelers bob; dance moves as in "Bops to music."

## Paint job: pinstripe (current)
- Warm gold double pinstripe (one bold, one fine line) wrapped around the upper shell just under the face screen.
- A single fine gold line around the lower body, echoing the stripe.
- Small rounded nameplate on his back with "Skitter" in gold script (swap the text if he gets a new name).
- Real build: gold vinyl pinstripe tape (1/4" + 1/8") over the glossy white, or a gold PETG inlay printed into a shallow groove. Nameplate printed white with gold raised lettering (filament swap at the letter layer).
