# banime40-case

Low-profile, two-piece, 3D-printed case for the [banime40](https://github.com/ChrisChrisLoLo/banime40) **v2.0** PCB. The plate is part of the top, and the PCB floats between the switches and the tray with no gasket and no PCB screws.

Printed and checked: the corner coupon pair and the full case both fit the real board.

    uv run python case.py     # writes build/

Outputs in `build/`:

| File | What |
|---|---|
| `tray.stl` | bottom piece, printed floor-down |
| `top.stl` | top piece with integrated plate, already flipped to print plate-face-down |
| `case.step` | both parts assembled, for viewing |
| `coupon_tray.stl`, `coupon_top.stl` | top-left corner test pair: pillar, lap joint, USB notch, 2x2 switch holes |
| `tray_feet.stl` | alternative bottom piece for sitting on a laptop: same outline, with two bar pockets and four foot holes in the floor |
| `foot_bars.stl` | the two bars for `tray_feet.stl`, printed plate-down |
| `coupon_feet.stl` | foot gauges for finding the span, width and height on the MacBook |

All dimensions live as constants at the top of `case.py`. The frame is the typing (switch-side) view: x right, y up, origin at the PCB's bottom-left corner, z up from the bottom of the tray.

## Measured inputs

Caliper measurements of the real board and hardware. Everything else is derived from these.

| Measurement | Value |
|---|---|
| PCB outline | 190.5 x 76.2 mm (10 x 4 keys at 19.05 mm pitch), corner radius 1.6 mm |
| PCB thickness | 1.6 mm |
| PCB back face to socket tops | 3.55 mm |
| PCB back face to top of Pro Micro + USB-C | 9.05 mm (Pro Micro on a header) |
| Plate top face to PCB back face | 5.15 mm (standard MX switch) |
| USB-C overhang past the PCB edge | 0.5 mm, on the left short edge seen from the switch side |
| USB-C centre | 28.3 mm below the top edge, seen from the switch side (row 2) |
| Brass standoff | round, O3.15 mm |
| Bolt head | O3.7 mm (countersunk flat head, about 1.3 mm tall with a ~0.45 mm cylindrical rim) |

Layout: 4x10 grid, all 40 positions populated. The PCB's six mounting holes, the reset button and the encoders are not used.

## Derived design values

| Value | Result | How |
|---|---|---|
| Tray height | 10.6 mm | 1.2 floor + 0.35 clearance + 9.05 |
| Top height | 5.2 mm | 1.6 plate + 3.6 skirt, so plate top is 5.15-5.2 mm above the PCB back face |
| Total height | 15.8 mm | |
| Outline | 195.6 x 87.6 mm | PCB + 0.3 clearance + 2.55 wall on the short ends; 5.7 mm wall on the long edges |
| Floor | 2.0 mm, 1.2 mm under the Pro Micro | recess is 34.5 mm from the left wall, +-10.5 mm around the USB centre |
| Plate | 1.6 mm | |
| Switch hole | 14.2 x 14.2 mm, plain square | hole size from the stock plate, `banime40/case/stl/Plate Final.stl` |
| USB notch | 13 mm wide, open to the bottom face, up to z = 7.2 mm | |
| Lap joint | 2.0 mm deep, same profile on all four sides | the top's 1.2 mm outer skirt, flush with the tray's outer face, wraps the tray's inner tongue (0.15 mm gap); the tongue is the wall left inside a rabbet 1.35 mm wide. The skirt bottoms out on the rabbet floor, and the tongue top sits 0.2 mm below the seam, so the clearance is hidden inside |
| Pillars | 6, at x = 5, 95.25, 185.5 mm on both long edges, 2.8 mm outside the PCB edge | |
| Pillar tray side | standoff pocket O3.4 mm with its floor at z = 4.0 mm; bolt hole O2.3 mm through the 3.0 mm ledge under it; bottom-face countersink: O4.2 mm straight for 1.0 mm, then a 90 deg cone to the bolt hole |
| Pillar top side | blind slot O3.4 mm, 4.0 mm deep above the seam, 1.2 mm of plate over it; the standoff is glued in | |

All exposed flat faces are multiples of the 0.2 mm layer height.

## Laptop feet

Lets the keyboard sit on top of a 14" MacBook Pro's own keyboard, with thin feet resting on the deck between the key rows. `tray.stl` stays the everyday bottom; `tray_feet.stl` swaps in for it and takes the same top.

Two bars, each 16 x 76.2 mm with a pair of feet 74 mm apart, sit in pockets in the floor of `tray_feet.stl` with their top flush with the floor, so they take no room inside. The feet poke down through holes in the remaining 1.0 mm of floor and stand 1.4 mm proud. Glue the bars into their pockets with CA (super glue) before fitting the PCB. The rubber sheets alone did not hold them: the floor ledge sits under the plate, so the tray's weight only reaches the feet through the glue.

| Value | Result |
|---|---|
| Foot lines | 74 mm apart, centred on the PCB (4 MacBook rows, measured with a ruler); bars centred 20 mm in from each end |
| Foot | 12 x 2.0 mm with rounded ends, 0.8 mm fillet on the contact edge, 1.4 mm proud |
| Bar | 1.0 mm plate, feet 2.4 mm long from the plate's underside (remaining floor 1.0 + proud 1.4) |
| Pocket | 16.6 mm wide, 1.0 mm deep, full cavity depth front to back |
| Foot hole | 12.6 x 2.6 mm (0.3 mm per side), rounded ends, through the remaining floor |
| MacBook row gap | a little over 2 mm; keycaps level with the palm rest |
| USB-C | `tray_feet.stl` thins the floor only under the USB-C shell (10 mm x 12 mm), not the whole Pro Micro |

Assumes the Pro Micro board itself sits at least 2.0 mm above the tray's bottom face, with only the USB-C shell hanging lower. If it does not, restore `RECESS_X1` for the feet tray.

The gauges in `coupon_feet.stl` are strips as deep as the case, engraved `span / width / height`: 74 / 2 / 1.4 won on the MacBook, the others change one value (span 73.5 or 74.5, width 1.6 or 2.4, height 1.4 or 2.6). `GAUGES` keeps the set as printed.

Earlier attempts that failed or were dropped: 0.6 mm deep recesses on the tray's bottom face for press-fit strips (the elephant foot closed their mouths far more on a full-size print than on the small coupon), and glued strips. The bars avoid both: nothing fits tightly against the bed face, the holes are 0.3 mm oversize per side, and the bars print plate-down with the feet up like the gauges.

Foot height depends on how thick the floor prints. If the feet stand too proud or too short, change `FOOT_LEN` by 0.2 mm. This printer prints about 0.15 mm thin.

The feet are PLA, which is hard: a layer of thin tape on the contact face protects the MacBook. Take the keyboard off before closing the lid.

## Print settings

- PLA, 0.2 mm layers, 0.4 mm nozzle, sparse infill.
- No supports. The tray prints floor-down and the top plate-face-down, which is how the STLs are oriented.
- The bolt countersink opens onto the bed. Its 45 deg wall is self-supporting.

## Hardware

- 6 brass M2 female-female round standoffs, O3.15 mm, 10 mm long. Glued 4.0 mm into the top; the lower end stops 0.6 mm above the tray's pocket floor, so the seam closes before the standoff end does.
- 6 M2 countersunk flat-head bolts (head O3.7 mm), one per pillar, from the bottom face. Length includes the head, which sits about 0.8 mm below the face, so M2x8 gives about 4.2 mm of thread in the standoff.
- Thin rubber feet for the underside. The bolt heads sit about 0.8 mm below the bottom face.

## Assembly

1. Clip the switches into the top's plate holes and seat the PCB on their pins, with the sockets and Pro Micro facing down.
2. Glue each standoff into its slot in the top (thin or medium CA), seated to the bottom of the slot.
3. Close the halves. The top's skirt drops over the tray's tongue.
4. Thread a bolt from the bottom face into each standoff, finger tight.

## Credits

The switch hole size is taken from the stock plate in [ChrisChrisLoLo/banime40](https://github.com/ChrisChrisLoLo/banime40), which is licensed CC BY-SA 4.0.

## License

Copyright (c) 2026 Tung Vu. Licensed under [CC BY-SA 4.0](LICENSE).
