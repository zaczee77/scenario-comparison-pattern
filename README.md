# Scenario comparison pattern

A pattern note and a small runnable reference demo for comparing what if scenarios side by side before any plan is chosen. The pattern connects to Spoke, a fintech cash planning project by Nirmeet Rao for founders and small teams. Spoke covers a runway forecast, what if scenarios, and bills matched with short term instruments that mature before payment.

## The problem

A scenario counted twice looks like two independent options and can crowd out a real one. A scenario with no burn recorded has no runway that can be computed at all. A scenario whose kind nobody defined cannot be compared against the known kinds on equal terms. Comparing plans built from unchecked inputs gives a ranking that looks precise and rests on nothing.

The fix is to check at intake, before any comparison is shown. A scenario needs an identifier, a known kind, a cash figure, and a positive burn. Accepted scenarios each get one runway figure computed the same way, cash divided by burn. The comparison reports the longest and the shortest runway among accepted scenarios only. The comparison itself chooses nothing and executes nothing, so the plan stays a plan rather than an action.

## What the pattern requires

1. Every scenario carries an identifier, a kind, a cash figure, and a burn figure.
2. Intake rejects a scenario with no identifier as a missing identifier and a repeated identifier as a duplicate item.
3. Intake rejects a scenario with no burn as a missing burn and a scenario whose burn is not positive as an invalid burn.
4. Intake rejects a scenario whose kind is outside the known set as an unknown kind.
5. The known kind list is held in one place, so every scenario is judged against the same set.
6. Runway is computed the same way for every accepted scenario, as cash divided by burn.
7. The longest and the shortest runway are taken from accepted scenarios only.
8. A rejected scenario is never ranked and never fills a slot in the comparison.
9. No scenario is executed by this comparison at any point.
10. No plan is chosen by this comparison at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented scenarios into the comparison. Six scenarios are accepted and four are rejected for four named reasons. Runways range from 3.0 months for item 6 to 8.0 months for item 3. It reports the longest and the shortest runway, and the scenarios executed count stays at zero. All of its built in checks pass.

The docs folder holds the pattern note: why checking happens before comparison, why each scenario is counted once, and what the demo does and does not model.

## What this is not

This demo is not the Spoke product and it is not financial advice. It works on invented scenarios in memory only, reads no file from disk, and contacts no bank or payment system. A real system would add the steps this demo does not model, such as live balances, income, and an actual planning flow. None of those are modeled here. No metrics, users, or outcomes are claimed for Spoke.

## Links

1. Portfolio: https://nirmeetrao.com
2. GitHub: https://github.com/Zaczee77
3. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
