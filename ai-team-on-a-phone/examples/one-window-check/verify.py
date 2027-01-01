#!/usr/bin/env python3
"""Recalculates the 31 December figures used in the paper. Run: python3 verify.py"""
from datetime import datetime as D
def t(s): return D.strptime(s, "%H:%M:%S.%f" if "." in s else "%H:%M:%S")
def gap(a, b): return (t(b) - t(a)).total_seconds()
def check(name, got, want):
    assert abs(got - want) < 0.06, (name, got, want); print(f"ok  {name}: {got:g}")
check("guest round, s (3 min 39 s)", gap("15:38:25", "15:42:04"), 219)
check("email to Grok Bot's draft, s (8 min 44 s)", gap("16:54:49", "17:03:33"), 524)
check("direct run, s", gap("17:15:22.276", "17:15:55.789"), 33.5)
check("direct run start to draft, s (about)", round(gap("17:15:22.276", "17:15:46")), 24)
check("second direct run, s", round(gap("17:35:04.732", "17:36:03.697")), 59)
check("six-assistant round, s (2 min 14 s)", gap("17:21:20", "17:23:34"), 134)
check("earliest sign-in to end of round, s (under 10 min)", gap("17:14:00", "17:23:34"), 574)
check("signed-in browser answers", 3 + 4 + 3 + 3 + 4, 17)
check("signed-in browser requests", 3 + 6 + 3 + 3 + 4, 19)
def plain(a, b, brk, rate): return ((b - a) * 24 - brk / 60) * rate
def mod(a, b, brk, rate): return ((b - a) % 1 * 24 - brk / 60) * rate
day, night = (9/24, 17.5/24, 60, 20), (22/24, 6/24, 30, 20)
check("day shift, plain formula", plain(*day), 150); check("day shift, MOD formula", mod(*day), 150)
check("night shift, plain formula", plain(*night), -330); check("night shift, MOD formula", mod(*night), 150)
check("Netlify releases in 300 credits", 300 // 15, 20)
