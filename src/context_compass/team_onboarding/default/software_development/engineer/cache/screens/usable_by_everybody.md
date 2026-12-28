# Usable by everybody: coding version

Purpose
- Build a screen that also works for somebody who has no mouse, or can't see it.

Use it when
- You build or change a screen that people use, even a plain page with one form.
- Somebody says "I can't use it without a mouse", or asks whether everybody can use it.
- A list reloads, or an item disappears, while somebody is choosing from it.

What changes for you
- Do five checks on the running screen. The names and numbers are from WCAG 2.2, the guidelines for accessible web pages:

| Check | How to do it |
| --- | --- |
| **Keyboard** (2.1.1) | Put the mouse away. Choose, review, correct and confirm with the keyboard, without having to be quick. Only what depends on the path of a movement, such as drawing, is an exception |
| **Focus order** (2.4.3) | The focus is where the next key press goes. Press Tab from start to end. You can always see the focus, and the order makes sense. The order comes from the code, and not from what you see. Somebody may hear "Pay" before the amount and the terms |
| **Name, role, value** (4.1.2) | Look at what the browser tells assistive technology about each control: its name, what kind it is, and whether it's selected. The name says what happens to which item: "Move delivery to Thursday", not "Select". Select it through assistive technology too. What the browser tells has to match what's on the screen |
| **Status messages** (4.1.3) | "Saving" and "That time is taken" have to reach somebody who can't see them, without moving the focus. In HTML, mark them with `role="status"`. Give the real page each kind of message, and look for the mark. Only one part of the page announces it |
| **Error prevention** (3.3.4) | For pages where people pay, sign, hand in a test, or change or delete their saved data. They can undo it, or it's checked and they can correct it, or they review it before they confirm. One of the three is enough |

- **Do them again after a refresh and after a refusal.** The usual fault: the list reloads, the focus stays on the first button, and that button now belongs to another item. Somebody who can't see the change moves the wrong delivery.
- Tie each control to its item by ID, never by its position. When the item is gone, put the focus on a message that says why, and what to do next. The server still checks the item when it saves.
- When people have to correct something, keep the page and their input, and move the focus to the errors. When your code changes the page without a reload, change its title, and move the focus to the new heading.
- Zoom in, and make the window as narrow as a phone. Nothing may cover the control that has the focus. For contrast, sizes and each state of a screen, open `cache/screens/how_it_looks.md`.
- Check the whole way, from the first link to the result. Parts that pass alone can still fail together.
- An automatic check finds only some of this. It doesn't show what a screen reader says, or whether anybody understood it. Let somebody who works that way try it (`working/let_somebody_try_it.md`).
- Write down what you checked, with what, and what's open. Never write that the screen "conforms". That takes every criterion that applies, on whole pages and for the whole task.
- What the law asks for isn't covered here. Ask the owner.
