---
title: "Munchy Oceans"
date: "2026-12-04"
tags: [typescript, threejs, vite, game-development, webgl]
summary: "A low-poly 2.5D eat-and-grow fish game that runs in the browser, with a 42-level campaign across ten ocean maps, built with Three.js, TypeScript and Vite."
image: "/static/img/munchy-oceans/coral-reef.jpg"
---

<!-- REVIEW before publishing: the "How I built it with Claude Code" section is written from the repo, not from your own notes. Please check it matches how you actually worked, then delete this comment. -->

![Munchy Oceans gameplay on the coral reef map](/static/img/munchy-oceans/coral-reef.jpg)
_Level 1, "First Bites", on the coral reef map. You start as the little angelfish near the top right._

## Overview

Munchy Oceans is a browser game where you play as a small fish that eats smaller fish, grows, and slowly works its way up the food chain without getting eaten by anything bigger. It's my own low-poly 2.5D take on Feeding Frenzy (PopCap, 2004), a game I played a lot as a kid.

I wanted to see if I could build a full game from scratch on the web, not just a small demo, so the scope grew quite a bit: a 42-level campaign, ten different ocean maps, more than 30 kinds of fish, power-ups, hazards, and a way to load your own custom levels.

See the full source code [here](https://github.com/parinwarishui/munchy-oceans).

## How It Plays

- **Food chain:** every fish has a tier. You can eat anything at your tier or below, and anything above it eats you.
- **Growth bar:** each fish you eat adds growth points. Fill a stage and you grow bigger, which unlocks the next tier of fish. Fill the last stage and you finish the level.
- **Frenzy:** eating quickly in a row fills a frenzy meter, which multiplies your points.
- **Apex predators:** sharks (and an orca) can never be eaten. They get a ⚠ warning on the edge of the screen a few seconds before they swim through.
- **Hazards and power-ups:** jellyfish stun you, mines explode on any fish that touches them, oysters can snap shut on you, pelicans scoop fish from the surface, and bubbles rising from the seabed give extra lives, speed or a short "eat anything" mode.

## The Home Chart

Instead of a plain level list, the home screen is a sea chart of the "Frenzy Coast". Each region is a chapter, from Sunny Shallows through Harbor Town, Buccaneer Bay and the Angler Caverns down to the Trench and the Sunken Ruins, with the levels as numbered dots along a ship's route.

![The Munchy Oceans home screen, a 3D sea chart of all 42 levels](/static/img/munchy-oceans/home-chart.jpg)
_The home screen: a tilted 3D sea chart with every level, and a panel showing the selected level's fish and events._

## Architecture

| Component       | Technology            | Purpose                                                         |
| --------------- | --------------------- | --------------------------------------------------------------- |
| Rendering       | Three.js (WebGL)      | Low-poly 3D fish, scenery, lighting and particle effects        |
| Game logic      | TypeScript            | Main loop, player, fish AI, spawning, collisions, camera        |
| Level format    | Zod                   | Validates every level file and checks the food-chain rules      |
| UI              | Plain DOM + CSS       | Home chart, HUD, menus and saved progress (localStorage)        |
| Build & deploy  | Vite, GitHub Actions  | Dev server, static build, deploy to GitHub Pages                |

The gameplay itself is 2D: fish only move on x and y. The z axis is only used for depth in the visuals, which is what makes it "2.5D".

## Building Levels from a Table

Hand-tuning 42 levels one by one would have been a nightmare, so the whole campaign is one table in `src/levels/campaign.ts`. Each row is short: the map, which fish sit at each tier, the fish to avoid, and which events are on. A level builder then works out everything else (fish sizes, speeds, spawn rates, how much growth each stage needs, and the world size) with the same rules for every level.

Custom levels use the exact same format. You can drag a `.json` file onto the page, and if anything is wrong, the home screen shows the exact field that broke the rules.

![Buccaneer Bay, a sunken shipwreck map](/static/img/munchy-oceans/buccaneer-bay.jpg)
_Buccaneer Bay: sunken pirate ships, and a mine dropping in near the top._

## Making Fish That Feel Alive

The fish AI was the part I rewrote the most. Smaller fish school together and flee from you, bigger fish hunt you, and every fish steers around mines (but still blunders into them when it's busy chasing or fleeing). Some fish have their own tricks: pufferfish puff up when something dangerous is in front of them, and cuttlefish squirt ink clouds that push you around in circles.

Each fish is built from three parts that can be mixed: a body template (shape, tail, fins), a pattern, and a colour palette. Adding a new colour variant is one line, and adding a new fish is mostly copying a similar one.

![The Angler Caverns map, lit only by the player's glowing lure](/static/img/munchy-oceans/angler-caverns.jpg)
_Angler Caverns: on the deep maps, the screen goes dark and the only light comes from your fish's lure and glowing things like plankton and crystals._

## Tech Stack I Learned

This was my first real project in a lot of these tools, so I learned a lot along the way:

- **Three.js**: scenes, cameras, lights, materials and building low-poly meshes in code, instead of loading models made in Blender.
- **TypeScript**: properly typing a project this big (around 9,000 lines) and letting the compiler catch mistakes before they turned into bugs in game.
- **Game loop basics**: a frame-by-frame update loop with capped time steps, a follow camera with a dead zone, hitboxes (a body capsule and a mouth circle), and simple steering behaviours for schooling, fleeing and hunting.
- **Zod** for validating data that comes from outside the code, like custom level files.
- **Vite** and **GitHub Actions** to build the game as a static site and deploy it to GitHub Pages.

## How I Built It with Claude Code

I built Munchy Oceans together with Claude Code, Anthropic's AI coding assistant, and I want to be upfront about that. I designed the game: the rules, the food chain, the maps, how each level should feel, and what was fun or not. Claude Code helped me turn those ideas into working code much faster than I could have alone, especially in Three.js, which I was new to.

In practice, I would describe a feature (for example "pufferfish should puff up only when a predator is in front of their face"), let Claude Code write a first version, then play it, find what felt wrong, and keep iterating until it felt right. A lot of my time went into playtesting and tuning: fish sizes, how fast predators should be, and whether a level was too hard. I also asked it to explain the code it wrote so I actually understood how things like the camera and collisions work, rather than just copying them.

It definitely wasn't perfect. Some first attempts were buggy or felt off, and some ideas took several rounds to get right. But working this way taught me how to break a big project into small, testable pieces, and how to read and question code instead of just accepting it.

## Limitations & Future Considerations

- There's no sound yet, which takes away a lot from the feel of a game like this.
- Collision checks compare every fish with every other fish, which is fine for around 80 fish but would need a spatial hash to scale up.
- I'd like to add a proper level editor in the browser, instead of editing JSON files.

## Links

- [GitHub Repository](https://github.com/parinwarishui/munchy-oceans)
