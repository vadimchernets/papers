# 31 December 2026: data and exercises

Two questions to ask of any round: did the other assistants return the work, and could somebody else use the accepted version?

| File | What it holds |
|---|---|
| [events.csv](events.csv) | The timed events of the email and browser rounds, 18 rows. Times are New York time (UTC-05:00); differences from the round's email are in seconds. A negative difference is a draft saved before the email went out |
| [follow-up.csv](follow-up.csv) | Nine later observations: the second direct run, the first synthesis of round 2 and its later edition, the two searches after the third email, the cross-check, and Muse's shortened and full briefs |
| [verify.py](verify.py) | Recalculates every difference in the table and twelve intervals quoted in the paper |
| [routes.md](routes.md) | 21 exercises, one for each kind of product: what to send first, what the recipient shows, and how to test a correction |
| [trial-log.csv](trial-log.csv) | An empty log for your own trials, one line for each recipient and version |

Run the check from this folder with Python 3.9 or later; it needs no packages:

```
python3 verify.py
```

*Evidence.* `O-Index` is a time in the mailbox index, `O-Body` the saved text, `R-Participant` a coordinator's own log or report. A time given to the minute stays at the minute. In round 2 the start of ChatGPT's answer is not recorded, and the table says so.

Two exercises to begin with. Subtract 16:54:49 from 17:03:33 and get 524 seconds. Then ask whether the first synthesis of round 2 (F03) could have used ChatGPT's answer (D31-10): compare the two times.
