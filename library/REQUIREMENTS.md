# Offline library: requirements

What the owner asked the offline library to be, in the owner's own words, with
where each request was made. This is the specification the library is checked
against; [INVENTORY.md](INVENTORY.md) records what exists and what is missing.

The library is the main priority of this repository and will also be used by
a larger project (owner, 2026-12-01), so it is kept self-contained in
`library/`.

## Sources of these requests

* Claude sessions on freebsd-dotfiles, session `4ca91fcc`, 2026-11-10 to 2026-11-15 (quoted verbatim below).
* Codex prompts on freebsd-dotfiles, 2026-11-03 and 2026-11-04.
* This repository's charter amendments A2, A3 and A7 (2026-11-30 to 2026-12-01) and the owner's messages of 2026-12-01.
* The freebsd-dotfiles project memory `docs-preferences` (2026-11-16), which recorded how the requests were interpreted at the time. Where it adds detail that is not in a quote, that is marked "recorded interpretation".

## The requests, in order

| # | Date | Request (verbatim) |
| --- | --- | --- |
| Q1 | 2026-11-03 (Codex) | "with rendered code blocks as well for examples like when i need the example template used for a function, hook, opcode, or a thing i have never encountered before" |
| Q2 | 2026-11-04 (Codex) | "please make sure all of the docs for C, C++, Rust, Go etc are all up to date and covers every possible thing available in each language" |
| Q3 | 2026-11-10 | "i think the offline docs are also not finished from what i could find? There is also another repo outside of this called the-book-of-secret-knowledge (we just need the systems programming, networking, distributed systems, systems design, and etc stuff it has) And also we need to have complete docs for our main programming languages as well" |
| Q4 | 2026-11-11 | "i also want the MIT Circuits and Electronics for my offline docs since i also need to do electrical engineering stuff for this dotfiles environment ; https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/lecture-notes/ \| this as well https://cburch.com/logisim/index.html \| i want mathmatical equations, algorithms, and etc related to electrical engineering, robotics, and hardware related etc with actual renders of what the symbols look like, what does each thing do, how do the laws work, what do they look like in render, how do they flow? etc" |
| Q5 | 2026-11-13 | "I have checked the docs, It is not as in-depth as i asked, we are also missing resources on cyberdecks, ESP32 boards, Raspberry Pi boards, Arduino boards, networking cables, Bluetooth, WiFi, BLE, STM32 boards, the different ports and interfaces, and a lot more on computer architecture, system design patterns, and it is also not as interactive as i envisioned and for the coding blocks part, add in multiple different versions like C/C++, Rust, Go, Assembly etc instead of just python and for the Logicism thing i only asked that you take the docs and parts from its original website to recreate it for the offline docs, not take the java app itself so please remove that java disclaimer in the docs for that." |
| Q6 | 2026-11-13 | "only do the docs update after everything else has been completed" (superseded on 2026-12-01: the library is now the main priority) |
| Q7 | 2026-11-13 | "And add in the quizzes, tests, exams, etc from the MIT course for the docs as well. Make it interactive with hints" |
| Q8 | 2026-11-13 | "Add in another for the docs again : FPGAs, Signals, and these courses as well as material : https://chic.caltech.edu/links/ \| https://djena.engineering.cornell.edu/2017_ece4070_mse6050.htm \| https://safari.ethz.ch/ddca/spring2026/doku.php?id=start \|" |
| Q9 | 2026-11-14 | "I have downloaded the pdf version of The Art of Electronics third edition for more in-depth and detailed work for the docs, and we need to add Smith Charts, and different things from RF, Electromagnetism, and other important things in Electrical Engineering, especially how to use them since i noticed a lot of the equations and laws were not explained properly on its use cases and how to do the calculations on them." |
| Q10 | 2026-11-14 | "Last thing to add is Verilog for the docs." |
| Q11 | 2026-11-15 | "Extra notes for Rust and Go, make sure the docs are also compatible or compliment Rustlings and Golings so that it has the same quiz or test format to learn properly." |
| Q12 | 2026-11-30 | "you dont need the nostromo-reader just the entire offline docs content since it is made as an ineractive and visual representation of all of the electrical engineering, and hardware hacking and or other stuff we wrote for it" (A2) |
| Q13 | 2026-11-30 | "i wanted an easier way of being able to practice my engineering and hardware hacking completely offline and i hope the current offline docs have the quizzes, tests, and exams i requested unless it never finished" (A3) |
| Q14 | 2026-12-01 | "im not sure if the offline docs cover the full electrical engineering content i asked for like the black magic smith chart etc" (A7) |
| Q15 | 2026-12-01 | "do we have everything for our offline docs? main priority should be that" and "focus on the offline docs since they will be used for another bigger project. Make sure we have everything for the offline docs" |
| Q16 | 2026-12-03 | "for references that arent from the electronics directory, must follow the exact same layout and design of Jon's Arm Reference with their own directory" |

## What the requests require

Each line cites the requests it comes from.

1. **Format.** Every page is generated local HTML with no network access. Non-electronics references use the project’s offline Jon’s Arm Reference layout. Each collection, and each short topic guide, has a dedicated directory (Q16). Electronics retains its own layout and drawn figures. No separate reader program (Q12).
2. **Depth.** Every equation and law states when to use it, shows a worked calculation with numbers, and gives something to try (Q5, Q9). Symbols are rendered, with what each part does and how current or signals flow (Q4).
3. **Interactivity.** Calculators, quizzes with hints, tests and exams, including material from the MIT 6.002 course's quizzes and exams (Q5, Q7, Q13).
4. **Code in several languages.** Code examples in C/C++, Rust, Go and Assembly, not only Python (Q5); Verilog on the digital-logic and FPGA pages (Q10); rendered example templates for an unfamiliar function, hook or opcode (Q1).
5. **Rust and Go practice.** Rust and Go exercises follow the Rustlings and Golings exercise format, so they work alongside those tools (Q11).
6. **Electrical engineering topics.** Circuits, symbols and laws (Q4); signals (Q8); Smith charts, RF and electromagnetism, with use cases and calculations (Q9, Q14); FPGAs (Q8); the "black magic" of high-speed and RF design: signal integrity and transmission lines (Q14; meaning confirmed by the owner on 2026-12-01).
7. **Hardware topics.** Cyberdecks; ESP32, Raspberry Pi, Arduino and STM32 boards; networking cables; Bluetooth, Wi-Fi and BLE; ports and interfaces (Q5); robotics mathematics and algorithms (Q4); hardware hacking (Q12, Q13).
8. **Computing topics.** More computer architecture; system design patterns (Q5); systems programming, networking, distributed systems and system design from The Book of Secret Knowledge (Q3).
9. **Programming-language references.** Complete and current documentation for C, C++, Rust and Go, and the other main languages (Q2, Q3).
10. **Course material kept offline.** MIT 6.002 lecture notes, quizzes, exams, homework and labs (Q4, Q7); the Caltech CHIC resources, Cornell ECE4070/MSE6050 (2017) and ETH Digital Design and Computer Architecture, spring 2026 (Q8).
11. **Logisim.** Its documentation and component reference recreated from its website; the Java application is neither shipped nor mentioned (Q4, Q5).
12. **The Art of Electronics.** The owner's own PDF is a reference for depth only: cite chapter and section, never copy its text or figures, never add it to the repository (Q9; recorded interpretation).
13. **Offline and complete.** Everything works with the network unplugged (Q13), and nothing licensed for personal use is committed; such files stay in the ignored `library/mirror/`.
