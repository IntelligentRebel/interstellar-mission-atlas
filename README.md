<p align="center"><img src="docs/screenshots/01_local.jpg" alt="Interstellar Mission Atlas" width="100%"></p>

<h1 align="center">Interstellar Mission Atlas</h1>
<p align="center"><b>How long to Tau Ceti? Pick a drive, pick a star, find out.</b><br>
25 propulsion systems, from Voyager to the Epstein drive, flown to 112,000 real stars, in your browser.</p>

<p align="center"><a href="https://intelligentrebel.github.io/interstellar-mission-atlas/"><b>▶ Open it in your browser</b></a> · <a href="README.fr.md">Version française</a></p>

---

Voyager would reach Tau Ceti in about 210,000 years. The Mormon generation ship of *The Expanse*, with its Epstein drive, takes 99 years. The Astrophage ship of *Project Hail Mary* takes 14 years for the people on Earth, and much less for its crew.

The atlas does that calculation for any star in the HYG catalogue: Hipparcos, Yale Bright Star and Gliese, about 112,000 stars with measured positions, and up to 440,000 if you also load Gaia's catalogue of nearby stars. Every trip is computed with special relativity, the rocket equation and the ship's real limits (fuel, thrust, the acceleration a crew can stand). Click a star, and the map shows the route, the travel time on Earth and on board, and the date of arrival.

<p align="center"><img src="docs/screenshots/02_wave.jpg" width="100%"></p>

## The 25 drives

| Family | Drives | To Tau Ceti (11.9 light-years), default settings |
|---|---|---|
| Today | Falcon Heavy, Starship, Voyager, solar sail, fission-electric ion engines, direct fusion | 33,000 to 540,000 years |
| Studied concepts | Daedalus, Icarus Firefly, fast Orion, Starshot-like laser sail, antimatter rocket, Bussard ramjet, a kinematics lab from 1 to 20% of c | 13 years (Bussard ramjet, *Tau Zero* scenario) to 360 years (Orion) |
| Generation ships | Enzmann, Torus World Ship, Bond–Martin, Dyson's Orion ark, *Aurora* (Kim Stanley Robinson) | 130 to 4,100 years |
| Fiction | *The Expanse* (Nauvoo, or any mass with the Epstein drive), *Project Hail Mary*, *Avatar* Venture Star, *The Three-Body Problem* Trisolaran fleet, *Star Trek TNG* warp | a few days (warp) to 740 years (Trisolarans) |
| Speculative physics | A warp bubble in general relativity, as a sandbox | about a year |

Each preset gives its source (paper, book, episode) and the ship's mass, fuel and architecture. Change any of them: double the dry mass of the Nauvoo, cut the Astrophage in half, and see what it does to the trip.

## The tools

<p align="center"><img src="docs/screenshots/03_habitable.jpg" width="49%"> <img src="docs/screenshots/04_wait.jpg" width="49%"></p>

- **Habitable targets**: confirmed planets ranked by Earth Similarity Index, with the travel time for your drive. Filters for Sun-like stars, stars with planets, and temperate Earth-sized planets.
- **Leave or wait?**: if ships keep getting faster, a ship that leaves too early is overtaken by those that leave later (Andrew Kennedy's “incentive trap”). The tool finds the best departure date.
- **Colonisation wave**: each colony waits, grows, then sends a ship to the farthest suitable star within range. The wave moves from star to star across a model of the Milky Way, follows the disc and the arms, and stops where stars are too far apart for the ships. With the *Hail Mary* drive, a 10-light-year range and 500 years between launches, it fills the galaxy in about 4 million years, less than a two-thousandth of its age. That is the Fermi paradox.
- **Itinerary**: a multi-stop journey, drawn on the map, with the time for each leg.
- **Human calendar**: departure and arrival dates, the age of a traveller on arrival (30 at departure, adjustable), and the number of generations on board.
- **Comparison**: every drive to the same star, side by side; click one to switch to it.
- **Link**: copies a link that reopens your exact simulation (drive, settings, star, itinerary).
- **Search** by name, HIP or Gliese number, with or without spelling mistakes (“Toseti” finds Tau Ceti).

## Honest about what is computed

What is calculated: travel times with special relativity (constant proper acceleration, cruise, braking), the rocket equation with the ship's real exhaust speed and mass ratio, the thrust and acceleration limits, and star positions from measured astrometry.

What is not: launch windows, planetary orbits, interstellar dust, gravity assists, the motion of stars during the trip (except in intercept mode, which uses measured velocities). The Milky Way view is a schematic reconstruction (100,000 drawn particles), not a map of measured stars. The fiction drives use the figures given by the books and films, read as literally as possible. The “Data & models” panel lists every source and every assumption.

## Use it

- **Online**: [intelligentrebel.github.io/interstellar-mission-atlas](https://intelligentrebel.github.io/interstellar-mission-atlas/), nothing to install.
- **Downloaded**: get `interstellar-mission-atlas-<version>.html` from the [Releases](https://github.com/IntelligentRebel/interstellar-mission-atlas/releases) page and double-click it. On first launch it downloads the HYG star catalogue once, and your browser keeps it. A downloaded copy checks GitHub for a newer version when it opens (one click turns that off).
- **Fully offline**: once the catalogue is loaded, “Offline copy” saves a single HTML file that contains both the simulator and the catalogue, for a computer without network.

Mouse: drag to rotate, wheel to zoom, right-click to pan, click to select a star, double-click to centre on it. Keys: **1** 3D, **2** top view, **3** edge view, **R** back to the Sun, **Space** play or pause, **F** full screen, **H** hide the panels, **?** help.

The interface is in English and French; it follows your browser's language.

## Editing the file

The simulator is one HTML file with no dependency. It refuses to run any inline script that is not listed, by hash, in its Content-Security-Policy. After editing a script, update the hashes, or the page stays blank:

```
python3 tools/csp.py index.html --fix
```

A GitHub check runs the same test on every pull request, and a new version (the `application-version` meta tag) is published automatically as a release.

## Licence and data

The simulator is free software under the [GNU GPL v3](LICENSE) or later. The star and planet catalogues are not in this repository; they are downloaded from their sources and keep their own licences: see [THIRD_PARTY.md](THIRD_PARTY.md).
