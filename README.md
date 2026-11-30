# Quiz Host

A host-led quiz competition you run from one browser, like a presentation. The host puts the **quiz arena** on the projector: a full screen view with the question, its multiple choice options, the timer and the score. Players call out their choice, the host clicks that option, and the arena reveals the answer straight away.

It's a single `index.html` file. You don't need to install anything, create an account or run a server.

## Features

- **Genres.** Math, Science, General knowledge, History, Geography, Literature, Sports, Technology, Art and music and Current affairs come built in. You can add, rename, recolour or delete genres.
- **Multiple choice questions.** Each question has 2 to 4 options (A to D) with one ticked as correct. A question can also be answered out loud with no options.
- **Quiz arena.** Once a round starts, the app switches to a full screen arena made for projectors: large text, big option tiles, the timer, the score and a progress row. The host's controls sit in a slim bar at the bottom that fades away when the mouse rests.
- **Lock in, then reveal.** Click the option the players chose and it's locked in as their final answer. Reveal it when you're ready: a right pick turns green, a wrong pick turns red and the correct option turns green at the same moment. If nobody answers, **Reveal answer** shows the correct option. The lock-in step can be turned off in Settings, and rapid fire always reveals at once.
- **Teams and a live scoreboard.** Add up to 8 teams. Questions go to each team in turn, every team's score shows at the top of the arena, and totals carry across rounds until you start a new game. Show the full **scoreboard** at any time, and finish with a **winner screen**. With passing on, a team can pass a question to the next team.
- **Questions added per genre.** Open a genre in the question bank and add questions there. The genre comes from the page you're on, so the form has no genre picker.
- **Pictures, sound clips and videos** on any question. Audio-visual questions need one; other rounds can have one too.
- **Spreadsheet import and export.** Build a question bank in Excel, Google Sheets or Numbers from the downloadable template, save it as CSV and import it.
- **Three round types**
  - *Standard*: one question at a time, each with its own timer.
  - *Audio-visual*: each question has a picture, sound clip or video. The host plays clips on the audience screen.
  - *Rapid fire*: one clock for the whole round. Marking an answer moves straight to the next question.
- **Automatic timer.** It starts as soon as a question appears. You can set default times for each round type in Settings, and give any question its own time.
- **Passing is a setting.** When it's off (the default), a question can't be skipped: its answer has to be marked or revealed first. When it's on, a Pass button skips the question for no points.
- **Only the host reveals answers.** With one screen, the arena never shows the answer until it's revealed. With two screens (a separate audience screen on the projector), the correct option is marked on the host's screen only.
- **Points** per round type, plus optional points taken off for wrong answers.
- **Two arena looks:** *Stage* (dark blue) for dim halls and *Classroom* (light) for bright rooms.
- **Sounds:** countdown ticks, a time up buzzer, lock-in, right and wrong tones, and a winner fanfare. You can turn them off.
- **Export and import** the whole question bank, media included, as one JSON file, to move it to another computer.

## How to use it

1. Download `index.html` and open it in Chrome, Edge or Firefox.
2. **Question bank:** pick a genre and add questions. Audio-visual questions need a picture, sound or video file.
3. **Run quiz:** choose the round type, the genres and the contestant, then click **Start round**. The quiz arena opens.
4. **One screen:** put the browser on the projector and press **F** for full screen. **Two screens:** click **Open audience screen** before you start, drag that window onto the projector, press **F** there and click it once so sound and video can play.
5. Run the round by clicking in the arena, or with the keyboard:

| Key | Action |
| --- | --- |
| `1` to `4` | Lock in the option the players chose (press it again to reveal) |
| `R` | Reveal the answer (in rapid fire: no answer) |
| `C` / `W` | Mark correct or wrong, for questions answered out loud |
| `U` | Undo the pick or the reveal |
| `N` | Next question |
| `S` | Show or hide the scoreboard |
| `B` or `.` | Blank the screen |
| `Page Down` or `→` | Next step: start, reveal, next question (presenter clicker) |
| `Page Up` or `←` | One step back (presenter clicker) |
| `P` | Pass (only when passing is on) |
| `Space` | Pause or start the timer |
| `F` | Full screen |

A presenter clicker works too, because it sends Page Down and Page Up. These keys also work on the audience screen. **Host console** in the control bar leaves the arena without ending the round.

## Where your data is stored

Questions and media are saved in your browser's IndexedDB storage, and settings in local storage. Nothing is uploaded anywhere. Clearing your browser's site data deletes the question bank, so use **Export all questions** to keep a backup.

## License

[MIT](LICENSE)
