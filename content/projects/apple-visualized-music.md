---
title: "Apple Visualized Music"
date: "2026-11-25"
tags: [swift, swiftui, macos, core-audio, audio-dsp]
summary: "A macOS app that turns the song playing in Apple Music into a full-window visualizer in the album cover's colours, and plays it through a live equalizer, filter and reverb, built with SwiftUI and Core Audio."
image: "/static/img/apple-visualized-music/fullscreen-player.jpg"
---

<!-- REVIEW before publishing: The "How I built it with Claude Code" section and the reason for building it are written from the repo, not your own notes. Please check them, then delete this comment. -->

![Apple Visualized Music in full-screen player mode, playing Aoi Shiori by Galileo Galilei](/static/img/apple-visualized-music/fullscreen-player.jpg)
_With the controls hidden, AVM becomes a full-screen player. Here it's playing "Aoi Shiori" by Galileo Galilei over the Bokeh style._

## Overview

Apple Visualized Music (AVM) is a small macOS app for Apple Music. It fills its window with the three most noticeable colours from the current song's album cover, drifting over dark water as soft bokeh, merging water drops, rain ripples or a school of fish. These shapes react to the music: the bass shapes flash on each kick drum, the treble shapes flick on each hi-hat, and everything swells with the song's loudness. Hide the controls and it becomes a full-screen player with the cover, song and artist.

It can also play Music through live effects on your speakers or headphones: a 10-band equalizer with all of Apple Music's presets, a low-cut and high-cut filter, and a reverb.

I listen to music almost all the time while working, and I've always liked the old music visualizers that came with media players. I wanted one that actually matches the song's album art and reacts to the beat, and I was also curious how audio apps on the Mac work under the hood.

See the full source code [here](https://github.com/parinwarishui/apple-visualized-music).

> Apple Visualized Music is an independent project. It is not affiliated with or endorsed by Apple.

## Architecture

| Component        | Technology                                      | Purpose                                                              |
| ---------------- | ----------------------------------------------- | -------------------------------------------------------------------- |
| UI               | SwiftUI, AppKit                                 | Main window with the visualizer, floating controls, menu bar control |
| Audio capture    | Core Audio process taps (macOS 14.2+)           | Captures only Music's audio, no virtual audio driver needed          |
| Effects          | AVFoundation, Accelerate (vDSP), custom DSP     | Equalizer, filter and a convolution reverb                           |
| Now playing      | Apple Events (NSAppleScript), iTunes Search API | Current song, cover art, playhead and player buttons                 |
| Real-time safety | C11 atomics (small C target)                    | Shares state between the audio thread and the UI without locks       |
| Testing          | Swift Testing                                   | Unit tests for colours, beat detection, loudness and the playhead    |

![The Bokeh visualizer in pink, with the control panel open, playing Sukish by AKB48](/static/img/apple-visualized-music/bokeh.jpg)
_The Bokeh style with the control panel open, playing "Sukish" by AKB48. The pink comes straight from the album cover._

## Capturing Apple Music's Audio

Most apps that change your Mac's audio need you to install a virtual audio driver like BlackHole or Loopback and switch your output device to it. macOS 14.2 added **process taps**, which let an app capture the audio of one specific app directly.

AVM taps only Apple Music, mutes Apple Music's own output while it's running, and plays the processed audio to your real output device. The tap and the output share one private "aggregate device", so everything runs on one clock and one real-time callback, with no drift between them. It also follows changes like switching to AirPods, a Bluetooth sample-rate change, or the macOS audio service restarting, and it makes sure Music is never left muted if something goes wrong.

## The Visualizer

The visualizer picks the three most evident colours from the cover art and gives each part of the music its own colour. Hits are detected as sudden jumps in a frequency band rather than just loud passages, so a steady bass line doesn't keep the bass shapes lit all the time. Everything is also compared against the song's own recent level, so it reacts the same way to loud pop and quiet classical music.

There are four styles: **Bokeh**, **Water drops**, **Rain** and **Fish**, plus **Focus** and **Speed** sliders. Colours cross-fade when the song changes.

![The Water drops visualizer in teal, playing Ao wo Sukuu by Atarayo](/static/img/apple-visualized-music/water-drops.jpg)
_The Water drops style, playing "Ao wo Sukuu" by Atarayo._

## The Reverb

The reverb is a convolution reverb that I first built for an earlier project, Reverb Room, and then ported into AVM. Instead of using a canned algorithm or a hosted plugin, it generates each room's stereo impulse response itself (early reflections plus a decaying tail), with sliders for size, pre-delay and tone, and presets from Room to Cathedral as starting points. Loudness matching and a true-peak limiter keep the reverb from making the mix muddy or suddenly louder.

![The effects panel with the filter, reverb and 10-band equalizer switched on](/static/img/apple-visualized-music/effects.jpg)
_The effects panel: the filter, the reverb, and the 10-band equalizer on the Bass Booster preset._

## Tech Stack I Learned

This project took me much deeper into macOS and audio than anything I'd done before:

- **Swift and SwiftUI**: building a native Mac app with a main window, a floating control panel and a menu bar extra, using Swift Package Manager without an Xcode project.
- **Core Audio**: process taps, aggregate devices, and why code on the real-time audio thread must never wait on a lock or allocate memory.
- **Digital signal processing**: biquad filters, FFT-based convolution with Apple's Accelerate framework, loudness measurement (ITU-R BS.1770), and basic beat/onset detection.
- **macOS permissions and code signing**: system audio recording permission, Automation permission to talk to Music, and signing the app so the permission doesn't reset after every build.
- **Testing in Swift**: unit testing the pure logic, like colour picking, hit detection and the playhead clock.

## How I Built It with Claude Code

I built AVM with the help of Claude Code, Anthropic's AI coding assistant, and I want to be honest about how much that helped. Real-time audio and Core Audio were completely new to me, and I wouldn't have been able to get this far in the same time on my own. I decided what the app should do, how it should look and sound, and spent a lot of time listening, testing and tuning it on my own Mac.

Claude Code helped me write and debug much of the low-level audio code, and explained concepts I'd never met before, like why the audio callback has to be lock-free and how an aggregate device keeps two devices in sync. When something sounded wrong (crackles, a muddy reverb, the visualizer reacting to the wrong things), I'd describe what I heard, try the fixes, and keep going until it sounded right to me. I also kept notes on the design decisions so I'd understand why the code is the way it is.

I'm still far from an audio engineer, and there are parts of the DSP I only understand at a high level. But this project gave me a much better feel for how audio software works, and for how to use an AI assistant as something to learn from, not just something that writes code for me.

## Limitations & Future Considerations

- It only works with Apple Music, and only on macOS 14.2 or later.
- The visualizer only reacts to the music while the effects are on. With them off, it rests at a steady tone.
- Some songs streamed from the Apple Music catalog have no artwork available to the app, so AVM looks the cover up online, which doesn't always find a match.

## Links

- [GitHub Repository](https://github.com/parinwarishui/apple-visualized-music)
