# Revive old documents

Purpose
- Make old documents true again, and keep what only they know.

Use it when
- The documents are far behind the code, or the wiki, the README, the tickets and the code each say something else.
- A document is true, but full of old notes, such as hand-overs and text that was replaced long ago.

Steps
1. On the first day, mark all of it "not checked", with the version that it describes, or "version unknown". Tidy nothing before that. A tidy page looks new, and is still wrong.
2. Until a page is checked, open the code to see what the software does. What was meant stands in the design. Without a design, ask the owner.
3. List every source, with one line for each: which question does only this one answer?
4. Begin with the parts that the next pieces touch. The rest stays marked.
5. What the code can tell, make again from the code: what runs, who uses what, who writes what. Don't correct the old page line by line. But before it goes, account for each of its lines: made again from the code, saved (step 6), or wrong. That's the Content Preservation Gate in each guide, and it holds here too.
6. Save what the code can't tell: reasons, promises, and what was left out on purpose. Take it to the owner as open questions, each with its page and date. When there's an architect, that role takes them into the design. A chat shows that something was talked about, and not that it was decided. None of it goes straight into the design. An open question goes on a ticket, and a fact into its section. Only then may the old text go. In one project, 1,800 lines of old notes held 21 decisions of the owner that stood nowhere else.
7. Check both ways: from the page to what runs, and from what runs back to a page. The first finds what is gone, and the second finds what nobody wrote down. Look hardest for a plan that reads as if it was built, and for "this can't happen" without a test behind it.
8. Let one place count for each fact, and let the others only point there. Delete a page when nothing of its own is left and the version history keeps it. Decisions stay, also the replaced and the refused ones.

Write down
- The list of sources: the question that each one answers, where the answer stands now, and checked or not, with the commit. Names, phone numbers and accounts don't go into any document in the repository.

Stop when
- The code and the design disagree. That's a finding for `subjects/compare_code_with_a_design.md`, and no reason to correct either one.
- A page has the only reason for a rule, and nobody knows whether it still counts. Keep the page, and ask.

Done when
- Every page is checked, points to the place that counts, or still says "not checked".
