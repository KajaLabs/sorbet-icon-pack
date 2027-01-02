# Icon style

## The reference: BerichtenBox 

This is the look every icon should have. What makes it work:

- **One solid pastel tile,** in the brand's colour. No pattern, no blocks fighting with the subject.
- **One big solid object** in white or one flat colour, filled in, not an outline.
- **Bold lines inside it.** One thick rounded line says "envelope". Nothing thin, nothing fiddly.
- **One accent** in a contrasting colour (the blue ribbon with the star).
- **A little life.** A slight tilt, or something coming in from the edge. Not a face, not a joke.
- **Still the app.** Same object, colour and accent as the real icon, redrawn simply.

Also liked: Amazon Shopping (short chunky arrow), Jumbo (the bag), Instagram (gradient as three solid colours),
Picnic (already chunky), PayPal, Netflix, PostNL.

## Rules

1. **Look at the real icon first.** Name its main shape, main colour and one accent. Those three stay.
2. **Logos keep their outline.** Never swap a logo for a letter or a new picture. Never leave it just recoloured either:
   simplify it, thicken it, round it.
3. **Filled, not thin.** Main lines 5 units or more on the 108 grid. Nothing under 2.
4. **Two to four colours,** flat, from the palette. No gradients.
5. **Normal size.** About two thirds of the visible tile. No zoomed-in crops of logos.
6. **A one-colour logo stays one colour.** Never fill its gaps with a dark colour.
7. **Speech bubbles are one smooth outline.** No pointed triangles.
   Rectangular: one tucked corner (radius 4). Round: a small tail with a rounded tip, blended into the circle (`bubble()`).
8. **Finished geometry.** Even gaps, aligned edges, centred, nothing touching or cropped by accident.
9. **Same brand, same background.** Apps of one brand share the exact tile colour (Steam and Steam Link, NOS and Teletekst).
10. **No almost-black tiles or screens.** The darkest blue is #454C73, and the colours on it are toned down.
11. **Room on the outside.** At least 7.5 units between the drawing and the edge of the visible icon, rounded corners included. Only a background feature or a
    deliberate choice may run off the edge (DHL's lines, Amazon's tape, the Facebook f, BerichtenBox, Jumbo).
12. **Visually centred.** Place the icon between the middle of its box and its visual weight, never all the way at the weight.
    - **Weight** is the average of three points: the centre of mass, the centre of the shape stretched around it, and the centre of the circle around it. Holes count as solid (Bitwarden's open half), pale parts count less.
    - **How far:** 60% of the way, 45% for loose shapes such as words and lines. Never more than 2.4 units. Measured in 361 store icons: designers who move a logo go about half the way. All the way was the worst guess of all.
    - **Wide at the top, pointed at the bottom** (shield, heart, pin): down. **Pointing sideways** (play button, paper plane): towards the point.
    - **Standing on a base** (house, person, trophy): up, but only 70% of that. It may stand a little low.
    - **A word inside a shape is a second middle.** Take the point halfway between the word and the shape. PostNL went wrong without this: the shape was balanced, but the word hung to the right.
    - `check_room.py` works all of this out, `check_room.py write` applies it. Then look at it small and with half-closed eyes: if it seems to lean or hang, the eye wins. Icons placed by eye go in `STAY`: TwitchCon, Shop, SkyShowtime.
    - **Words with a tail** (p, y, g): about 1.5 units lower than measured, or they float. Shop, SkyShowtime.

## Palette

The background is the brand's own colour, softened to the nearest one here. Only make a new colour when none is close enough to recognise the brand.

| Use | Colour |
|---|---|
| **Black and nearly black brands** (Teletekst, NOS, Netflix, X...) **and Google's set** | dark blue `#454C73`, the only "black". Colours on it: the softened set in `set13.py` |
| Navy brands (Steam, Steam Link, Eventim) | `#41609F` |
| Colourful logos without a brand background (RAR) | the same dark blue. Slate `#626D99` is no longer a background of drawn icons, only a detail colour |
| Red | `#FF797C` coral, `#EC676C` deeper red |
| Orange, amber | `#FF9B6E`, `#FFC689` |
| Bright yellow brands (Snapchat, Flipkart, Mercado Libre) | `#FFD97F`, with a dark blue drawing or outline |
| Green, teal | `#75C597`, `#31CFCC`, `#31A0AC` |
| Blue | `#5EC9FF`, `#33ACF0`, `#2B95D6`, `#6C8CF5` |
| Purple | `#9D88E8`, `#8670D4` |
| Pink | `#FF518E`, `#E8437F`, `#FFB3D1` |
| Brands with a colour of their own | Discord `#7C87F2`, FedEx `#7658BE`, hollandsnieuwe `#5B529A`, VGZ `#4DA583` (the middle of its five leaf colours, in `set18.py`), Liseberg `#FFD3DE` |

- **No plain white backgrounds.** Use the brand's colour, also when the real icon is white. Exception: 9292, whose logo is black and white squares.
- A black real icon only gets the dark blue if black is the brand's look. Spotify stays green and Twitch purple.
- `icons.py` stops when a drawn icon has a plain white background or one of the old dark shades (`#535D87`, `#626D99`).

## Checks

- Equal room around the mass, and nothing closer to the edge than rule 11 allows?
- Next to BerichtenBox, does it look like the same set?
- Next to the real icon, is it clearly the same app, without looking like a pastel filter over it?
- Clear at 48 px, with the label covered?

## Google logos are one set

Google, Chrome, Gmail, Drive, Photos, Maps, Meet, Play Store, Find Hub, Lens, Google One, Google TV, Home, Assistant, Authenticator, Wallet and Gemini all use the dark blue
tile `#454C73`, the same red, yellow, green and blue, and straight colour joins. No white panel behind the logo and no round blobs where colours meet.
When one changes, look at all of them side by side.

## Tilt

Only a few loose objects tilt (about 8 degrees): BerichtenBox, Outlook, Docs, Photos (OnePlus), IR Remote, Notes and the Balatro cards. Everything else is straight,
unless the real logo itself is slanted.

## Soft gradients

One of the two themes under Style. The other is Sorbet, the normal flat one. The drawings stay flat; `Look.gradient` adds the gradients, so never draw one into an icon.
- Every colour goes from a lighter to a deeper shade of itself, top left to bottom right. Logos get about half of that. White stays white.
- Brands whose real icon is a gradient get their own colours: `FADE` in `icons.py`.
- When the logo's colour is close to its background (McDonald's), the gradient is almost flat, or the logo disappears.
- Black backgrounds (`#454C73`) stay flat, exactly as in Sorbet. The logo on them does get its gradient.
- The hue hardly moves (about 2 degrees), so the brand's colour stays the brand's colour. Until 5.31 it moved 11 degrees and YouTube turned orange.
- Yellows and oranges get stronger at the deep end, not darker, or they turn brown.

