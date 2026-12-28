# Did it help: planning version

Purpose
- Find out whether a change did what it was made for, and say how far that answer goes.

Use it when
- Something is meant to get better, and somebody will want to know whether it did. Best before it's built, while the number from before can still be counted.
- "Down 28%! The message works."
- The day has come on which somebody looks whether it helped.
- The owner asks whether it was worth it, or an old idea comes back and nobody knows how it ended.

## Don't use it when
- Everybody can see the result at once, it can do little harm, and it's cheap to take back. Make it, and watch. A page that loads again needs no trial.
- Something does harm now. That's `team_onboarding/default/software_development/general/team/incident_loop.md`, and it waits for no count.
- The question is whether it was built as agreed. The tests and `team_onboarding/default/software_development/general/team/release_loop.md` answer that.

## Ask first
- "What should change, for whom, and what is the number today?" When nobody has counted it, count it now. A number from memory, or one that was counted another way, can't be compared with a later one.
- "How much better does it have to get, so that it's worth keeping?"
- "What mustn't get worse, and how much could you live with?" Whoever would have the damage says that.
- "May some people go without it for a while?" That gives the fairest comparison. It's hard to defend when it keeps people from harm.
- "How sure do you have to be?" When it's cheap and easy to take back, the counts are enough, and you go on watching. When it's expensive, hard to undo, or others rely on it, they aren't. Then somebody has to say before the start how many cases it takes to tell a gain from chance. How to work that out isn't covered here. Ask the owner for a person who is trained in statistics, or plan more weeks, because more cases leave less to chance.

## The rules that make it what it is
1. **Count before the change, the way you'll count afterward** (the baseline). Take a normal stretch of time. After an unusually bad month, the next one looks better whatever you do.
2. **Write the rule before anybody sees a result.** Once the numbers are there, everybody finds a way to read them that looks good.
3. **Unknown isn't good.** Cases without a result stay visible. Count them all as good once and all as bad once, and report both ends. A case that isn't settled yet stays out until it is.
4. **Compare with a group that went through the same weeks without it** (the comparison group). Take its change off yours, and say how the two groups differ.
5. **Count everybody who was meant to get it, and not only those who got it.** People who couldn't be reached differ in other ways too. How many it reached is a number of its own.
6. **Say it in percentage points, with both rates beside it.** From 9.0% to 6.5% is 2.5 points. "28% fewer" is the same fall, and sounds like far more.
7. **Whoever built it doesn't measure it.** With only one developer, you do.
8. **The answer has a limit.** It's never "it works". It's "it worked for these people, in these weeks, by at least this much".
9. **A no is written down like a yes, with its reason.** Otherwise the same idea comes back, and nobody remembers that it failed.

## How to run it with this team
**Plan.** Counting the time before is a piece of its own, and it comes first. The count is a query or a script in the repository. Another agent reads it like any other code, because most mistakes hide there. Five answers stand beside it. Here they are for a parcel service and "nobody was at home":

| Decide | Example |
| --- | --- |
| Which cases count? | Parcels that went out for delivery. Canceled ones are a number of their own. Otherwise the rate gets better because the hard cases disappear |
| What is good, and what is bad? | A neighbor who takes it in is good. A parcel that comes back is bad |
| When is a case settled? | On the evening of that day |
| Which record is the proof? | The driver's entry. A message that went out says nothing about who was at home |
| What about cases without a record? | They are unknown, and they make the range wider |

**Get ready.** Before the change goes live, write the rule on a ticket of its own:
- The number, and the mark that it has to reach.
- What should move first on the way there, such as more people who pick another day. When that doesn't move, you know where the idea broke.
- Who gets it, who doesn't, from which day to which, and how unusual days count.
- What mustn't get worse (the guardrails), each with its limit and the person who agreed to it.
- What stops it at once, such as a message to the wrong person, and who may do that.
- How many cases it takes, and how many unknown ones are too many.
- Who counts, who decides, and on which day.

The owner agrees to it. That's a yes to try it. Putting it on the live system takes a yes of its own, and so does keeping it. Only counts go on the ticket, and no names. What a law says about records on people isn't covered here. Ask the owner.

**Who goes without it?** Best is to let chance decide, because a group that you pick always differs in some way. That takes four things:
- The owner says openly that some go without.
- The software saves each person's group before the result is known.
- Each group has enough cases.
- The groups share nothing, such as a waiting list.

Second best is a group that's there anyway, such as the other depot. When a group would have only a handful of cases, give it to everybody. Then compare with the time before, over a stretch that you fix now, and write down that this shows less.

**Look.** While it runs, look only for harm, and whether it runs. Read in the live system's own records who was meant to get it, who got it, and when. The number waits for its day, also when it looks good early. On that day, read in this order, and stop at the first line that isn't true:

| What has to be true | When it isn't |
| --- | --- |
| 1. Nobody is harmed | Stop it, on any day. That's an incident |
| 2. It ran, with enough cases and few unknown ones | Nothing is decided. Go on longer, or find out what became of the unknown ones |
| 3. Nothing got worse that mustn't | Hold it. A gain here doesn't pay for harm there |
| 4. The number reached its mark, even at its worse end | It didn't help enough. Take it out, or try something else |
| 5. There is still a gain after the comparison | Nobody can tell. The weeks could explain it |

With unknown cases, each rate has two ends. When less is better, the gain is at least the lowest rate from before minus the highest one from after. Four other things move a number:

| What | How to check it |
| --- | --- |
| The weeks: a season, a holiday, another change | See what the other group did |
| The mix: fewer of the hard cases than before | Compare each kind with itself. For one number over all kinds, use the new rates with the old shares. Add up cases before you divide, and never average percentages |
| The counting: a new rule, a new record, a new habit | Count the same cases both ways. When you can't, report two series, and don't join them |
| Chance: a few hundred cases move by a point or two on their own | Run this with your numbers. The rate is the one over both times together |

```python
import random


def chance_alone(groups: list[tuple[float, int, int]], gain: float, tries: int = 2000) -> float:
    """How often chance alone gives this gain, although the change did nothing.

    A group is its rate of bad cases, its cases before, and its cases after.
    The first group was meant to get the change, and the second one wasn't.
    """
    rng = random.Random(1)

    def share(rate: float, cases: int) -> float:
        return sum(rng.random() < rate for _ in range(cases)) / cases

    hits = 0
    for _ in range(tries):
        falls = [share(rate, before) - share(rate, after) for rate, before, after in groups]
        hits += falls[0] - falls[1] >= gain - 1e-9
    return hits / tries


assert 0.2 < chance_alone([(0.0775, 600, 600), (0.08, 600, 600)], gain=0.015) < 0.3
```

The sample treats every case as separate. People who come up more than once make the real swing larger. An answer then looks like this:

"North depot, four weeks in March: 39 of 600 parcels came back, after 54 of 600 in the four weeks before. That's 9.0% to 6.5%, so 2.5 points, and the mark was 1. The south depot had no message, and went from 8.5% to 7.5%. So 1.5 points are left. If the message did nothing, chance alone would still show that in about one of four tries. We keep it, because it's cheap and one switch takes it back. We count again in June. Parcels to companies weren't part of it."

**Replan.** Bring the owner the answer with one proposal: keep it, change it, keep it for some, take it out, or find out one named thing first. Don't propose "for some" just to lose the people with the bad results. Put the cost beside the gain: the work against its estimate, and the monthly bill against section 6 of the HLD. "Was it worth building?" and "Is it worth keeping?" are two questions. The work is paid for either way, so the second one weighs only what it costs and brings from now on.

**Close.** The try closes with its answer. The need stays open until it's met, also when the try failed. The day of the next look is often months away, and perhaps no agent runs then. So put it on the service ticket. Ask the owner to put it in their own calendar too, with what they say to a new agent on that day: "Open the ticket about the message, and count again." Everything else stands on that ticket.

## What changes for the other roles
- **Architect:** the design says what should get better, the number today, and how it's counted.
- **Developer:** builds a switch that takes it back. Records who was meant to get it, who got it, and when. Keeps each person in one group.
- **Owner:** agrees to the mark and the limits before the start, and decides at the end.

## Watch for
- "All twelve tickets are closed" as proof. Closed work isn't a better result.
- A mark that moved after the result was there, or another number that suddenly counts.
- A number that gets better while people are no better off. Fewer parcels come back, because more of them wait in a shop, and nobody has theirs any sooner. Add the number that people care about, and keep the old one beside it.
- Two changes in the same weeks. Nobody can tell which one it was.
- A list on which everything has helped. Somebody leaves out the failures.

## Done when
- The rule has an older date than the result.
- The ticket holds both counts, the comparison, the answer with its limits, and what would make you look again.
- The owner has decided. A no stands there with its reason.

## Then open
- `working/put_a_decision_to_the_owner.md` to bring the answer to the owner.
- `cache/running/bring_people_along.md` when people keep the old way beside it.
- `cache/running/switch_off.md` when it has to go.
- `subjects/what_it_costs.md` for what it costs each month.
- `cache/risk_first/evolutionary.md` when every step of a plan gets measured like this.
- `cache/risk_first/lean_discovery.md` to try an idea before anybody builds it.
