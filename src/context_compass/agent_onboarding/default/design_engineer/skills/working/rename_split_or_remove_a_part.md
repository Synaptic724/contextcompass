# Rename, split or remove a part

Purpose
- Change a part in all the docs at once, so that the old name and the new one both lead to the right place.

Use it when
- A plan or a hand-over gives a part a new name, splits it, joins it with another one, or takes it out.
- Somebody searched for a word, and found nothing. Then only the list of other names is for you.

Open first
- The part's whole entry, and its design entry. The name is the only link between the two.

Steps
1. With the docs patch, settle the names. The architect names what is new, in the design patch. In a split, the half that keeps the promise and the data keeps the name. When neither clearly does, both get new names, so that nobody takes a half for the whole.
2. Search the old name everywhere, and list each place in the docs patch: the four context docs with "Running It", the four design docs, the HLD and the SDDs, open patches, open tickets, and the page for newcomers. What is the architect's, that one changes in its last turn.
3. Go through the old entry line by line. Each line goes to one part, to both, or is gone. Look hardest at who writes which data, what starts by itself, and the alarms.
4. With the hand-over, look for what still runs or still reads, before an entry goes: a job, a table, a report, a flag, an old version that is still live. As long as there is something, the entry stays, and says what is left.
5. Write the old name on one list, `## Other Names` in `src_components`. The heading stands in the index, so a reader finds it.
6. When there is a graph, carry the authored lines over to the new node before you clear the old one.
7. Write on the ticket that the architect has the last turn. The design docs get the new names there too, before it closes. Until then, the pair has no partner, and that's no finding.

The list of other names

```text
## Other Names
| You look for | Go to |
| --- | --- |
| Messages | Notices, since commit 9c41e07 |
| refund | Billing. It says "credit" |
| Night Importer | Gone since commit 4f2c1a9. Supplier Feed took over |
```

- It also takes the words that people search for and don't find.
- Finished patches and closed tickets keep the old name. The list leads on from there.

Write down
- In the docs patch, each place that has the old name, and what becomes of it.

Stop when
- Something still needs the part that goes, and no plan says what happens to it. Tell the project manager.

Done when
- The old name and the new one both lead to the right place, and the part has one name on both sides.
