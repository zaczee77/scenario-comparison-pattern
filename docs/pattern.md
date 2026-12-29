# Pattern note: compare scenarios only after checking them

## Why checking happens before comparison

A ranking is only as sound as the entries inside it. Checking identifier, kind, and burn ahead of comparison puts the decision where it costs nothing, and leaves the ranking for scenarios that can actually be compared on equal terms.

## Why each scenario is counted once

A scenario with a repeated identifier would appear twice in one comparison and could take both the longest and the shortest slot on paper. Intake keeps one entry per identifier, so each distinct scenario is ranked exactly once.

## Why runway is computed one way

Runway means cash divided by burn for every accepted scenario in this pattern. Holding the formula in one place means a difference in the ranking reflects a difference in the inputs, not a difference in how two entries happened to be computed.

## Why a rejected scenario is never ranked

A scenario with no identifier cannot be tracked, and a scenario with a repeated identifier would be counted twice. A scenario with no burn, or a burn that is not positive, has no runway that can be computed. A scenario with a kind nobody defined cannot be placed in the known set. Naming the reason for each rejection lets the source fix the record and resubmit it, instead of the gap surfacing later as a missing option.

## Why the comparison executes nothing

Comparing is a separate step from choosing and from acting. Choosing has its own review and its own confirmation. Keeping the scenarios executed count at zero makes that boundary explicit and keeps a planning demo from standing in for a planning flow it does not model.

## What the demo models

1. A scenario list with identifiers, kinds, cash figures, and burn figures.
2. A known kind list held in one place.
3. Intake checks for identifier presence, duplicates, burn presence, positive burn, and known kind.
4. One runway formula applied to every accepted scenario.
5. A longest and a shortest runway taken from accepted scenarios only.
6. A count of scenarios executed, which stays at zero.

## What the demo does not model

1. Real balances. The demo uses invented amounts in memory only.
2. Income or inflows. The demo models cash and burn only.
3. A choice between scenarios. The demo ranks and chooses nothing.
4. Financial advice. The demo encodes no recommendation for any team.

## Grounding

The pattern connects to Spoke, a fintech cash planning project by Nirmeet Rao for founders and small teams, covering a runway forecast, what if scenarios, and bills matched with short term instruments that mature before payment. No metrics, users, or outcomes are claimed for Spoke. The demo is framed as a reference demo only, and the scenarios, kinds, and amounts in the demo are invented for illustration.
