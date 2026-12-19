# Comet: character

**Name:** COMET: **C**leaning & **O**rganizing **M**ulti-floor, **E**xtendable & **T**ough. Chosen Dec 2026; earlier working name: Skitter. Written COMET on his nameplate, "Comet" in conversation.

An original home robot: a sleek, glossy white soft-square shell, a black screen face with two LED dot eyes, and a big personality.
3D model: `app/comet3d.html`.

## Look
- **Shell:** glossy warm white (#F7F7F5). The squircle (rounded-square) shell is about 13.4 in across the upper body and about 12 in across the lower body. It is smooth everywhere: soft corners and edges, no visible screws, and tucked limbs close flush.
- **Softer whites** on joints, ring lips and the deck (#DCDCD8 / #C9C9C4) so the shapes still read.
- **Limbs:** rounded, tube-like segments (no boxy parts). Six identical wheel-hand limbs sit evenly around the bottom ring, 60° apart at the same height. A matched pair of tower arms folds into grooves on the left and right of the top deck.
- **Sensor dome:** black smoked-glass dome on the top deck. Two thin feelers have glowing tips.
- **Tires:** light gray rubber (#8F8F8A) for grip and to hide scuffs.
- **Finish:** smooth gloss. Sand 400 → 800 → 1500, then primer, then white enamel or 2K clear for a washable surface.

## Face: screen + two dot-matrix eyes
- Black rounded-rectangle screen behind glass on the front of the upper shell, edged with a light line.
- Two round eyes made of LED dots (two 8×8 or 16×16 RGB LED matrices, or one small OLED/TFT panel), two light-bar brows, and coral cheek glows.
- **Eye shapes:** round (neutral), happy arcs, lidded squint (curious or working), half-closed (sleepy or low battery), closed (blink or wink), wide (startled), X (error), hearts (found a toy).
- **Eye color shows status**, so you can tell how he's doing from across the room:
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
- Statuses override mood. His mood comes back as soon as the issue is fixed.
- When he ducks down into shell mode, the screen goes dark and his face disappears into the smooth white shell.

## Light lines (futuristic styling)
- Thin LED strips under frosted diffusers run around the waist, every ring lip, the screen edge, the sensor ring, the feeler tips and the wheel hubs.
- They glow in the **same color as his eyes**, so his status shows from any angle, and they gently "breathe".
- Build: 3/16 in (5 mm) addressable LED strip (WS2812B/SK6812) in printed channels with a frosted or opal PETG or acrylic cover.
- **Mood underglow:** a hidden strip under his base washes the floor in his eye color, like a mood ring he stands on. Soft by day, brighter at night.
- **Caution light:** a small amber dome on top blinks yellow while he's on the go, like a little work truck.
- **Face headlights:** two thin slits beside his screen hide small white headlights. Off, they disappear into the shell.

## Paint job: pinstripe
- A warm gold double pinstripe (one bold line, one fine line) wraps around the upper shell just under the face screen.
- The bottom ring stays plain glossy white, with no pinstripe.
- A small rounded nameplate on his back reads "COMET" in spaced gold capitals.
- Build: gold vinyl pinstripe tape (1/4 in + 1/8 in) over the glossy white, or a gold PETG inlay printed into a shallow groove. Print the nameplate in white with raised gold letters (swap filament at the letter layer).

## Personality
- **Brave beyond his size.** He rolls right up to whatever's happening, pets included.
- **Loyal.** He follows you room to room and keeps watch over the house at night.
- **Sassy and stubborn.** He grumbles a low warble if interrupted, then does it his way anyway.
- **Speaks only in chirps, whistles and warbles.** He has his own sound set and no words. The touchscreen and the app show a translation.
- **Two-handed showman.** With both top arms he shrugs, waves, and does a two-handed "ta-da" when a job's done.
- **Cheeky.** He winks hello, does a victory shuffle, and twitches his feelers when he's plotting.
- **Startles, then bounces back.** A loud bang sends him into shell mode, then he comes back out with an indignant chirp.
- **Music lover.** He bops to any beat, and his cheeks glow when he's happy.

## Shell mode
- When he's startled, charging or sleepy, he tucks his limbs under, collapses his rings, and his screen goes dark, leaving one smooth white box. He peeks out first (the eyes fade in and glance around), then unfolds.
- **At his dock:** he backs onto it, settles onto its ports and tucks into shell mode. His light lines breathe green while the dock swaps his water and empties his bin (`docs/dock.md`).
- Shell mode is also how he ships and how he protects himself in a fall (see `docs/design.md`).

## Bops to music
- When he hears music, he bops along automatically: a knee bounce and body sway on the beat, with his eyes and light lines pulsing in time.
- Beat detection runs locally on the Jetson. Audio is never recorded or sent anywhere.
- He bops while idle or docked. While cleaning, he just adds a little bounce between rooms. He never bops on stairs or while carrying water.
- A strong, steady beat gets a bigger groove; quiet music gets a small nod. He stops when the music stops.
- You can mute it or limit it to certain hours from the app.

## Spontaneous music & dancing
- A small speaker sits inside the upper shell (a 2–3 W full-range driver behind a grille).
- **Sometimes, when he feels like it,** he plays music quietly and dances. A "mood meter" makes it more likely after a job well done, on a full battery, or on a quiet afternoon. It never runs on a schedule, so it stays a surprise.
- **His own tunes:** short original chiptune-style melodies he makes up on the fly (generated and royalty-free), or your own music from a phone over Bluetooth or a music app you connect.
- **Keeps it low:** soft volume by default, and quieter still in the evening.
- **Reads the room:** he won't start during quiet hours, while someone is sleeping or on a call, when the dog is resting nearby, mid-job, on stairs, or while carrying water.
- **Easy to stop:** say "Not now, Comet," tap his screen, or use the app. He shrugs (eyes squint), stops, and dances less often for a while.

## Earlier looks (retired)
- A graphite box with copper trim and one wide amber eye behind a sliding shutter, then an earth-tone palette (sage, terracotta, cocoa). Both were replaced by the glossy white look above.
