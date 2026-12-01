# ORGANISM — a short film for Jana

A Bio-Dome-style (1996) opening-credits animation, drawn entirely in code (canvas 2D + Web Audio).
No video, no copyrighted assets: just `index.html` and the song `organism.mp3`.

**Play it (best):** https://robertboettchersf.github.io/organism-intro/

Also works via raw.githack: https://raw.githack.com/RobertBoettcherSF/organism-intro/main/index.html
(githack shows a one-time "One more step / Open the page" notice first.)

Tap the big button (browsers block autoplay with sound). Works on phone and desktop. Replay at the end.

## What's in it
- Fake projector flicker and film-leader countdown (synced to the sung count-in)
- Mixed-case white credits over huge drifting purple ghost text
- Title *ORGANISM* built from "object letters" (coffee cups, paper, cigarettes, envelopes, starfish)
- Car-windshield POV with objects flying past the glass, crumpled-paper wipes, spinning kaleidoscopes,
  graffiti / trash / radioactive / slime collage flashes
- The Suno lyric script on screen, line by line, with words popping in on the vocal timestamps (script wording such as "code" and "a bad old joke", even where the automatic transcript slipped)
- Key words in distinctive styles: ORGANISM, UNDERLINED, AGAIN, FOR YOURSELF, DIRECTION, ONE DAY AT A TIME
- Full lines wrap on a phone; they are never rotated
- Synthesized sound effects (projector whir, whooshes, paper crunch) layered quietly over the music

## How it was timed
`tools/analyze.py` runs faster-whisper (word timestamps) and librosa (beat tracking, ~184 BPM grid) on the track.
The result is in `tools/timing.json`; the beat grid is embedded in `index.html` and every cut lands on a beat.

## Preview a moment
`index.html?t=42.6` renders the frame at 42.6 seconds without starting playback.

Music: Robert Boettcher with Suno. Animation and sound effects: Organism Robert (a Grok Bot production).
