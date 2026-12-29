# Demo: scenario comparison

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every scenario, kind, and amount in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 scenario_demo.py

## What it does

1. It receives 10 invented scenarios, each with an identifier, a kind, a cash figure, and a burn figure.
2. Intake rejects a duplicate item, a missing identifier, a missing burn, and an unknown kind, which leaves 6 accepted scenarios.
3. It computes runway the same way for each accepted scenario, as cash divided by burn.
4. It reports runways of 6.0 months for item 1, 4.0 for item 2, 8.0 for item 3, 5.0 for item 4, 4.5 for item 5, and 3.0 for item 6.
5. It reports item 3 as the longest runway and item 6 as the shortest runway. It executes no scenario, and the scenarios executed count stays at zero.

## Expected result

Six scenarios are accepted and four are rejected, one for each named reason. The longest runway is 8.0 months and the shortest runway is 3.0 months. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Spoke product and not financial advice. It reads no live balance, contacts no bank, and executes nothing on any system.
