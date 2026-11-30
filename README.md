# Quiz Host

A host-led quiz competition you run from one browser. The teacher (the host) controls everything from the **host console**. Students watch a separate **audience screen** on the projector, which never shows an answer until the host reveals it.

It's a single `index.html` file. You don't need to install anything, create an account or run a server.

## Features

- **Genres.** Math, Science, General knowledge, History, Geography, Literature, Sports, Technology, Art and music and Current affairs come built in. You can add, rename, recolour or delete genres.
- **Questions added per genre.** Open a genre in the question bank and add questions there. The genre comes from the page you're on, so the form has no genre picker.
- **Three round types**
  - *Standard*: one question at a time, each with its own timer.
  - *Audio-visual*: each question has a picture, sound clip or video. The host plays clips on the audience screen.
  - *Rapid fire*: one clock for the whole round. Marking an answer moves straight to the next question.
- **Automatic timer.** It starts as soon as a question appears. You can set default times for each round type in Settings, and give any question its own time.
- **Passing is a setting.** When it's off (the default), a question can't be skipped: its answer has to be marked or revealed first. When it's on, a Pass button skips the question for no points.
- **Only the host reveals answers.** The answer appears on the host console only. It's hidden behind a press-and-hold cover in case the console is projected. The audience screen doesn't receive the answer until it's revealed.
- **One contestant or team per round.** Points per round type, plus optional points taken off for wrong answers.
- **Two audience screen looks:** *Stage* (dark blue) for dim halls and *Classroom* (light) for bright rooms.
- **Sounds:** countdown ticks, a buzzer, and correct and wrong tones. You can turn them off.
- **Export and import** the whole question bank, media included, as one JSON file, to move it to another computer.

## How to use it

1. Download `index.html` and open it in Chrome, Edge or Firefox.
2. **Question bank:** pick a genre and add questions. Audio-visual questions need a picture, sound or video file.
3. **Run quiz:** choose the round type, the genres and the contestant, then click **Start round**.
4. Click **Open audience screen**, drag that window onto the projector and press **F** for full screen. Click it once so sound and video can play.
5. Run the round from the host console, or with the keyboard:

| Key | Action |
| --- | --- |
| `R` | Reveal the answer |
| `C` / `W` | Mark correct or wrong |
| `N` | Next question |
| `P` | Pass (only when passing is on) |
| `Space` | Pause or start the timer |
| `A` (hold) | See the answer on the host console |

These keys also work on the audience screen, except `A`, so you can run a round with a single screen.

## Where your data is stored

Questions and media are saved in your browser's IndexedDB storage, and settings in local storage. Nothing is uploaded anywhere. Clearing your browser's site data deletes the question bank, so use **Export all questions** to keep a backup.

## License

[MIT](LICENSE)
