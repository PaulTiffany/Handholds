# How The Handholds was made

[The film](README.md) · [Transcript](delivery/Transcript.md) · [Credits](delivery/Credits.md) · [Conference evidence](#agi-26) · [Attribution](#rights)

Paul Carver Tiffany III made *The Handholds* for **What We Built Together in 2026**, the BGI Commons Omega Builders session on December 18. Paul and ChatGPT developed the story from the projects. Paul chose the performances, approved the text repair and accepted the finished cut. Codex assembled the soundtrack, built the moving picture and synchronized the two.

A person draws a cyan line. A machine can answer in another color. By the end, four colored lines carry the music. In between, three of them meet for one family. The scaffold on the first frame comes from [AlphaClaw’s illustrated philosophy](https://github.com/PaulTiffany/AlphaClaw/blob/main/PHILOSOPHY.md). Its builders return when the film asks what a team can leave for someone else.

## What appears in the film

Times here are **minutes and seconds in The Handholds**. The [shot list](record/shots.json) preserves the decimal start time and incoming dissolve for each composition. The [picture inventory](record/picture.csv) records the 57 files read by the two picture reels, with sizes and SHA-256 hashes. Some evidence appears as newly typeset text or plotted values. The table identifies those sources too.

| Film time | Material on screen | Evidence and limits |
| --- | --- | --- |
| 00:00 | Builders on a scaffold | *Handholds*, from the original [Chad art archive](https://github.com/PaulTiffany/AlphaClaw/blob/main/assets/chad/PROVENANCE.md#handholds). The drawings illustrate a philosophy. |
| 00:03 | June · Chalked | [The Terms](https://paultiffany.github.io/chalked/eula/), the [three-minute tour](https://paultiffany.github.io/chalked/tour/), the [sprint brief](https://github.com/PaulTiffany/chalked/blob/d2dc644/SPRINT_BRIEF.md) and a new browser recording of the local board at revision `d2dc644`. With simulated agents, two attempted removals of a human mark failed. A person then erased one mark along with its dependent replies. [Test record](record/board-test.json) |
| 00:44 | July · Bellman Shadow Pricing | Excerpts from Paul’s [BGI Open Build project film and interactive presentation](https://paultiffany.github.io/come-to-AGI-26/BGI-Open-Build/) at `409300c`, including the decision boundary. New graphics draw on the [Compitum synthesis](https://github.com/PaulTiffany/compitum/blob/submission/bellman-shadow-pricing/experiments/fabricpc/FINAL_SYNTHESIS.md) at `d4c0bbd`. See the two tests below. |
| 01:21 | The reading and the concert | Paul’s complete closing thought for the July narration appears in type. The proof film returns at 01:29. Four moving traces pick up the four registers of the soundtrack. |
| 01:59 | August · AlphaClaw | The project logo, Derek Tiffany’s [overview](https://youtu.be/IIjwI9CX4Vs) and [V3-B research](https://github.com/PaulTiffany/AlphaClaw/blob/a7dc5db/RESEARCH.md). For the tested Qwen model, the perceive-once path cost 2.7% more at one reasoning step and 37.1% less at eight. V3-B used direct model calls metered through OpenRouter, outside OmegaClaw. |
| 02:16 | The encounter | The [Team 13 listing](https://bgicommons.org/teams/13), a Constitution page, Sheila’s proposals, Derek’s diagram and film, and the original Wiki instructions. The three paths converge at the end of the passage. |
| 02:56 | Chad and the grace to be wrong | A sequence from [the archived illustrations](https://github.com/PaulTiffany/AlphaClaw/tree/a7dc5db/assets/chad), including *Allowed to Fail*, *Plan Survives Failure* and *Handholds*. The archive records the generating models, selection decisions and file digests. |
| 03:36 | September · StickerBook | [Mechanical play](https://paultiffany.github.io/stickerbook/) recorded locally with [scripted pointer gestures](record/gestures.json). The six original settings are farm, beach, school, playground, space and theater. Animated project stickers illustrate the proposed division of work between language, action selection and the host’s authority to admit a move. |
| 04:16, 04:30, 04:46 | The powered run, playground and return to September | Silent excerpts of [I’m Upping My P(HOP)](https://youtu.be/vpu4tmhyj04). The original film replays [September 30 runtime receipts](https://github.com/PaulTiffany/stickerbook/blob/a49d702/video/data/proof.json) in compressed time. The retrospective also shows the [September 26 baseline](https://github.com/PaulTiffany/stickerbook/commit/d81b375). |
| 04:55 | An invitation to 2027 | StickerBook worlds exchange objects in an animated proposal. The [contributor guide](https://github.com/PaulTiffany/AlphaClaw/wiki/Contributing), [BGI Commons](https://bgicommons.org/) and the scaffold return. The proposed exchange remains future work. |
| 05:40 | Finale and credits | The final sung invitation, the closing cadence of *Six Miniatures* and the source credits. |

**Two different Bellman results.** The team used [TrueAGI’s FabricPC](https://github.com/trueagi-io/FabricPC) to test whether predictive coding could help price scarce resources. The price of an action has to account for the future opportunities it consumes. In [tranche 6.5](https://github.com/PaulTiffany/compitum/blob/submission/bellman-shadow-pricing/experiments/fabricpc/tranche6_5/REPORT.md), the corrected discrete charge reduced measured regret from 1.829 to zero. Even shuffled beliefs tied at zero in that environment. The harder [tranche 7 pilot](https://github.com/PaulTiffany/compitum/blob/submission/bellman-shadow-pricing/experiments/fabricpc/tranche7/REPORT.md) made the optimal action depend on belief. Ridge regression recovered the full available gap and FabricPC recovered 15.4%. These were research experiments in [Compitum](https://github.com/PaulTiffany/compitum), separate from live routing.

**Who could contribute.** BGI Commons HyperSprint #1, OmegaClaw, Team 13 lists Derek Tiffany, Sheila and Paul Carver Tiffany III. Paul identifies Sheila Tiffany as his mother and Derek as his brother. He reported on August 15 that Sheila had read the Constitution to understand how people think. On August 17, Eastern time, he reported her proposals for page numbers, no aphorisms and an eighth-grade reading level. Someone has to be able to point to a passage, say what it means and invite another reader into the discussion. The film credits the proposals to Sheila and makes no claim about their adoption.

The film shows the first page of the [OpenBGI Constitution for Beneficial AGI, Draft 0.6](https://docs.google.com/document/d/11cTcfq8biFMSppDqG-P-7uIaZMSr7prfsiI5EkVZ0LM/edit?tab=t.0), initially authored by Ben Goertzel. The title refers to the copy captured for the film. The public document may evolve.

Derek, a chief AI architect, contributed diagrams and video production. His [measurement diagram](https://github.com/PaulTiffany/AlphaClaw/blob/8418547/assets/diagrams/measurement-path.svg) gives way to the original film he narrated and edited. The [August 15 AlphaClaw and Docent Wiki revision](https://github.com/PaulTiffany/AlphaClaw/wiki/Contributor-Workspace/1df625c7be6d66aa47a250385b9d1ef54e53785d) invited people to type or dictate into templates for domain rules, edge cases and provenance. The family account is Paul’s. The visual record consists of public project materials and graphic interpretation. No family meeting was staged.

**What the playground demonstrates.** The [browser surface](https://github.com/PaulTiffany/stickerbook/blob/a49d702/web/README.md) separates the mechanical demo from the powered runtime. [BGI Foundry’s Omega](https://github.com/BGI-Foundry/Omega/tree/main) runs two roles in the powered prototype. One interprets language. The other uses Jev to choose among available actions. A deterministic kernel decides which moves can happen. That constraint leaves questions about the meaning and suitability of replies open. See the project’s [responsible use notes](https://github.com/PaulTiffany/stickerbook/blob/a49d702/docs/RESPONSIBLE_USE.md). The wider-industry passage stays with dated project evidence and makes no claim of copying.


## AGI-26

**Supplementary historical evidence · July 29, 2026.** The [AGI Society](https://joinagisociety.org/) featured Bellman Shadow Pricing during Dr. Matthew Behrend’s FabricPC community spotlight at AGI-26. SingularityNET published the [Day 2 recording, cued to Bellman](https://www.youtube.com/watch?v=kQBwtgkHnC4&t=27542s). Neither this broadcast nor the conference slide was cut into *The Handholds*. The project’s own Open Build video supplies the film excerpts.

**The times in this table belong to the external conference recording** in hours, minutes and seconds. Paul personally verified these five cues.

| AGI-26 Day 2 | Event |
| --- | --- |
| [7:26:43](https://www.youtube.com/watch?v=kQBwtgkHnC4&t=26803s) | BGI Open Build segment |
| [7:35:59](https://www.youtube.com/watch?v=kQBwtgkHnC4&t=27359s) | FabricPC community project spotlight begins |
| [7:38:33](https://www.youtube.com/watch?v=kQBwtgkHnC4&t=27513s) | Time-series modeling projects introduced |
| [7:39:02](https://www.youtube.com/watch?v=kQBwtgkHnC4&t=27542s) | Bellman Shadow Pricing discussed |
| [7:39:39](https://www.youtube.com/watch?v=kQBwtgkHnC4&t=27579s) | Applause |

[**Original slide 10 · Timeseries Modeling**](https://docs.google.com/presentation/d/1zWXsP7JIAgczjWH-mPuf29s1VGL0GdmmQvobK-ZSu54/edit#slide=id.g3f5f082e637_1_52) in *BGI Open Build - AGI 26* names **Bellman Shadow Pricing** and **Paul Carver Tiffany III**. It recognizes the novelty of pricing scarce resources for sequential routing through belief states and the economic insight about discrete actions. It commends the controls, including shuffled and inverted beliefs, hidden Markov model and oracle comparisons, and three seeds per learning rule. The recognition concerns the framing and the design of the investigation. The experiment reports above give the actual results.

### Another work made with Chalked

[**Back to the Drawing Board**](https://youtu.be/n2HJy1-dEHA) is Paul’s November 2026 music video made using Chalked. It postdates the June project and its [original tour](https://paultiffany.github.io/chalked/tour/). The tour and Terms provide images in this documentary. The November work is a related viewing suggestion only. By contrast, the linked AlphaClaw and StickerBook videos are both related works and picture sources.

## From ten recordings to one score

Paul auditioned six narrative recordings, three instrumental recompositions and one cantata. The [ingest code](production/ingest.py) matched each take by its embedded Suno ID against the production manifest, then checked duration and any duplicate files. The public [take register](record/audio.csv) identifies the selected files by digest. The [sound edit](record/edl.json) gives source in and out points, playback rates and destination times in seconds.

| Source | Part in the film |
| --- | --- |
| N01–N02 · [Underscore I](https://suno.com/song/66df5b78-bc45-447d-ba0b-cb0679bd6979) | Chalked, Bellman and the concert of models |
| N03–N05 · [Underscore II](https://suno.com/song/25ca03ea-ecab-4438-a2f5-f639615467d0) | AlphaClaw, the encounter, Chad, StickerBook and the retrospective |
| N06 · [Underscore III](https://suno.com/song/67b6742e-681a-4c34-a64b-a5f37e5930b1) | The invitation to 2027, using the second reroll |
| C01 · [Six Miniatures](https://suno.com/song/ecb7551b-0a5d-4192-8ae1-1e4880e33ca4) | The opening, sung responses, instrumental interludes and closing cadence |

The cantata’s three sung passages all occur in its first 27 seconds. The later piano and strings answer the family story, the quicker piano figure accompanies play, and the original ending resolves the last invitation. The [cue sheet](record/cues.json) locates their entrances. The cantata excerpts total 49.195 seconds before overlaps.

**The silent reading.** The approved N01 take cuts off mid-word. Paul approved ending the voice after “I saw something else” and showing the full 21-word paragraph over the first underscore at 01:21. The [transcript](delivery/Transcript.md) marks it as on-screen text. No replacement voice was made. The edit trimmed two false starts from N05 and used pitch-preserving tempo adjustments of 1.2–5.5% outside N03. The encounter keeps its recorded pace and pauses.

[Mixing](production/mix.py) removes low rumble, brings forward consonants and reduces the music in the speech range. Speech and the foreground cantata control up to 9.3 dB of smooth attenuation on the underscores. The family passage takes the accompaniment down another 1.5 dB. The stereo master is 48 kHz, 24-bit PCM.

## Picture, text and verification

1. [Capture](production/capture.py) recorded local project behavior with Playwright and Chromium. The Commons team and portal captures date to December 17. The render reads these frozen images and clips. It does not call live models.
2. [Acoustic inference](production/infer.py) and [forced alignment](production/align.py) combined the supplied timings with local Wav2Vec2 CTC scores, monotone alignment and listening adjustments. The sound edit maps 798 narrated and 31 sung words into [master time](delivery/Word%20timings.csv). [Post-edit measurements](record/sync.json) compare corresponding acoustic peaks, with 95th-percentile absolute differences under 22 ms for narration and 28 ms for singing. These checks concern the matched peaks only.
3. The [shot score](production/film.py) uses [Skia drawing functions](production/stage.py) for type, diagrams, moving lines and word highlights. Four frequency bands of the actual mix animate the points of light. [Rendering](production/render.py) split the picture at exactly 175 seconds. [Finishing](production/finish.py) joined the reels with one uninterrupted audio encode, 132 selectable English cues and [13 chapter marks](record/chapters.json).
4. A preview informed corrections to framing, labels and movement. The [delivery check](record/qc.json) reports 10,588 frames of 1920 × 1080 H.264 at 30 fps, 352.933 seconds, AAC stereo, −16.09 LUFS integrated and −1.78 dBTP. Each of 35 ten-second interval checks found zero samples of offset between the encoded track and PCM master.

**Accepted master SHA-256**<br>
`2fde603789317e313717fef2e5e274972c29b0a8a51bfb74b99d0c40ebe997ba`

The [original checksum list](delivery/SHA256SUMS.txt) covers the six files in the accepted delivery. The MP4 and WAV remain with Paul. The publication sheet and two thumbnail exports were made afterward. The public repository includes the editorial tools and records. A complete film render also needs the local archive of licensed source media, voice takes, timing inputs, acoustic maps and fonts. The [build script](production/build.py) writes new masters and belongs in a separate working copy of that archive.

### Reproducing the thumbnail

The [SVG composition](publication/thumbnail.svg) combines the AlphaClaw scaffold, StickerBook butterfly, four original paths and live type. The [renderer](publication/render.mjs) uses local assets when present. Otherwise it reads two pinned project files into memory, verifies their published SHA-256 values and renders both formats at 1280 × 720. With Node.js 22 and the original Windows Garamond and Gill Sans MT fonts installed, run from the repository root.

```sh
npm install --no-save --no-package-lock playwright@1.60.0
npx playwright install chromium
node publication/render.mjs
python publication/verify.py
```

Chromium substitutes local fonts where necessary, so typography and byte hashes can change across systems. The reference [PNG](delivery/thumbnail.png) and [JPEG](delivery/thumbnail.jpg) are both below 2 MB. The verifier uses Python 3.11 or later and the standard library. With Paul’s original MP4 present it also checks the master digest and chapter metadata using ffprobe.

<a id="rights"></a>
## Rights and attribution

**© 2026 Paul Carver Tiffany III.** Paul licenses his rights in *The Handholds*, its original editorial composition, publication artwork, text and repository contributions under the [Creative Commons Attribution 4.0 International License](LICENSE). Credit the author, link the work and the [license](https://creativecommons.org/licenses/by/4.0/), indicate changes and retain applicable source notices. No endorsement is implied.

Suggested credit for an adaptation of the complete film follows.

> *The Handholds* (2026) by Paul Carver Tiffany III, [source and credits](https://github.com/PaulTiffany/Handholds), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Includes adapted visuals from *AlphaClaw — multimodal in, symbolic out* by Derek Tiffany and Paul Carver Tiffany III, and *The Hypothesis Surface — AGI-26* by Paul Carver Tiffany III, both CC BY 4.0. Narration performed using Paul Tiffany’s authorized synthetic voice. Music composed with Suno.

Add a description of your changes. See the [film credits](delivery/Credits.md) for the individual works and music links.

- **AlphaClaw.** Original overview and diagrams by Derek Tiffany and Paul Carver Tiffany III, [CC BY 4.0 media notice](https://github.com/PaulTiffany/AlphaClaw/blob/main/LICENSE-MEDIA). Derek narrated and edited the source film. Excerpts are shortened, resized and retimed. The project diagram is rendered and reframed. The source soundtrack, including prettyjohn1’s Pixabay music, is absent from this film.
- **BGI Open Build.** *The Hypothesis Surface — AGI-26*, Paul Carver Tiffany III, 2026, [CC BY 4.0](https://github.com/PaulTiffany/come-to-AGI-26/blob/main/LICENSE). The project video is excerpted and retimed without its sound. The interactive display is captured and reframed.
- **Chalked and StickerBook.** Paul Carver Tiffany III. Original project art, tour and P(HOP) images are cropped, animated or excerpted without source audio. [Chalked](https://github.com/PaulTiffany/chalked/blob/main/LICENSE), [AlphaClaw](https://github.com/PaulTiffany/AlphaClaw/blob/main/LICENSE) and [StickerBook](https://github.com/PaulTiffany/stickerbook/blob/main/LICENSE) retain their own software licenses. See also the [StickerBook dependency notices](https://github.com/PaulTiffany/stickerbook/blob/main/NOTICE).
- **Illustrations.** The [Chad generation records](https://github.com/PaulTiffany/AlphaClaw/blob/main/assets/chad/PROVENANCE.md) identify *Handholds* as a Recraft V3 output and document source-specific conditions, including a Recraft restriction concerning model training. The thumbnail places that illustration beside the [original butterfly](https://github.com/PaulTiffany/stickerbook/blob/a49d702/assets/_generated_sprite_refresh/cropped/butterfly/rest.png). The film license covers Paul’s contributions to the composition. Source assets, fonts, logos and third-party material retain their own terms.
- **Sound.** Paul confirms that his paid Suno subscription provides commercial-use rights for these performances. [Suno’s guidance](https://help.suno.com/en/articles/9601665) distinguishes commercial use from copyright eligibility. The grant covers rights Paul holds. Authorization for the synthetic narration applies to this performance. No voice model or personal endorsement is offered.
- **Documentary evidence.** The Commons pages, Constitution and contributor history are attributed above. The conference recording, slide deck and related videos remain with their respective creators. Their inclusion as references does not extend the film’s license to those works.
