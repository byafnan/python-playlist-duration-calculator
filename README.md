# Playlist duration calculator

[![tests](https://github.com/afnanamirruddin/python-playlist-duration-calculator/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-playlist-duration-calculator/actions/workflows/tests.yml)
[![Open playlist_duration_calculator.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-playlist-duration-calculator/blob/main/playlist_duration_calculator.ipynb)

A nested-loop program for a music streaming service. It reads three playlists of three songs, classifies each song as Short, Normal or Long, warns about long songs, and prints a summary per playlist. It is written with loops and selection only, without lists, tuples or functions.

## Rules

| Length (minutes) | Category |
|---|---|
| below 3 | Short |
| 3 to 5, inclusive | Normal |
| above 5 | Long, prints *Alert: 'song' is too long!* |

A length must be greater than zero. Each playlist summary shows the total, the average (total / 3) and the number of Long songs, all to two decimals.

## Sample run

```text
======= MUSIC PLAYLIST DURATION CALCULATOR =======

Name your playlist >>> Morning Drive
==================
 PLAYLIST 1 ===================
Playlist Name : Morning Drive
--------------------------------------------------

Song 1
Enter song name      : Sunrise
Enter duration (min) : 2.5
Category             : Short

Song 2
Enter song name      : Open Road
Enter duration (min) : 4
Category             : Normal

Song 3
Enter song name      : Long Way Home
Enter duration (min) : 6.2
Category             : Long
Alert: 'Long Way Home' is too long!

---------------- PLAYLIST SUMMARY ----------------
Playlist Name    : Morning Drive
Total Duration   : 12.70 minutes
Average Duration : 4.23 minutes
Long Songs       : 1
==================================================

Name your playlist >>> Study
==================
 PLAYLIST 2 ===================
Playlist Name : Study
--------------------------------------------------

Song 1
Enter song name      : Rain
Enter duration (min) : 3
Category             : Normal

Song 2
Enter song name      : Pages
Enter duration (min) : 5
Category             : Normal

Song 3
Enter song name      : Quiet
Enter duration (min) : 3.75
Category             : Normal

---------------- PLAYLIST SUMMARY ----------------
Playlist Name    : Study
Total Duration   : 11.75 minutes
Average Duration : 3.92 minutes
Long Songs       : 0
==================================================

Name your playlist >>> Workout
==================
 PLAYLIST 3 ===================
Playlist Name : Workout
--------------------------------------------------

Song 1
Enter song name      : Pulse
Enter duration (min) : 0
Invalid duration! Enter a positive value.
Enter duration (min) : 3.2
Category             : Normal

Song 2
Enter song name      : Sprint
Enter duration (min) : 2.8
Category             : Short

Song 3
Enter song name      : Finish Line
Enter duration (min) : 5.5
Category             : Long
Alert: 'Finish Line' is too long!

---------------- PLAYLIST SUMMARY ----------------
Playlist Name    : Workout
Total Duration   : 11.50 minutes
Average Duration : 3.83 minutes
Long Songs       : 1
==================================================

END OF PROGRAM
```

## Worked check

Morning Drive: 2.5 + 4 + 6.2 = 12.70 min, average 12.70 / 3 = 4.23 min, one Long song (6.2).

## Design

| Input | Process | Output |
|---|---|---|
| playlist names, song names, lengths | outer `for` per playlist; inner `for` per song; validation loop; `if/elif/else` category; running total and Long counter | category per song, alerts, playlist summary |

## Test cases

| ID | Input | Expected |
|---|---|---|
| PL-01 | 2.5, 4, 6 | Short, Normal, Long; total 12.50, average 4.17, 1 Long |
| PL-02 | 3, 5, 5.01 | Normal, Normal, Long (edges); total 13.01, average 4.34 |
| PL-03 | 0 then 1 | error once, then accepted |
| PL-04 | Long song | *Alert: 'name' is too long!* |
| PL-05 | second playlist | total and Long count start again from zero |

## Limitations

- Non-numeric lengths raise `ValueError`.
- The number of playlists and songs is fixed at three, as the brief requires.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook playlist_duration_calculator.ipynb
```

Open `playlist_duration_calculator.ipynb`, run the code cell and type your answers when asked.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
