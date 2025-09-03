#import "@preview/finite:0.5.0": automaton

#import "@preview/slydst:0.1.4": *

#show: slides.with(
  title: "DFA Solver",
  subtitle: none,
  date: none,
  authors: ("Agustín Yornet",),
  layout: "medium",
  ratio: 4 / 3,
  title-color: none,
)

#let string = "aabbaa"
#let lightBlue = blue.lighten(80%)
#let upArrow = text("⬆")

== Introduction
Given the following DFA and the input string $w = string$, does the automaton accept or reject the string?
#align(center + horizon)[
  #automaton(
    (
      s0: (s1: "a", s2: "b"),
      s1: (s0: "a", s2: "b"),
      s2: (s0: "b", s1: "a"),
    ),
    final: "s0",
  )]

== Step 1
We start at the initial state, which is s0.
#align(center + horizon)[
  #grid(
    rows: 2,
    grid.cell(
      automaton(
        (
          s0: (s1: "a", s2: "b"),
          s1: (s0: "a", s2: "b"),
          s2: (s0: "b", s1: "a"),
        ),
        final: "s0",
        style: (s0: (fill: lightBlue)),
      ),
    ),
    row-gutter: 1cm,
    box(stroke: 1pt, inset: 0.2cm,
    grid(
      align: (center + horizon, center + horizon),
      rows: 2,
      columns: string.len(),
      column-gutter: 0.2cm,
      grid.cell(string.at(0), fill: blue.lighten(80%)),
      grid.cell(string.at(1)),
      grid.cell(string.at(2)),
      grid.cell(string.at(3)),
      grid.cell(string.at(4)),
      grid.cell(string.at(5)),
      [⬆],[],[],[],[],[]
    ))
  )
]

== Step 2
We process the first symbol of the input string, which is 'a'.
#align(center + horizon)[
  #grid(
    rows: 2,
    grid.cell(
      automaton(
        (
          s0: (s1: "a", s2: "b"),
          s1: (s0: "a", s2: "b"),
          s2: (s0: "b", s1: "a"),
        ),
        final: "s0",
        style: (s0-s1: (stroke: blue)),
      ),
    ),
    row-gutter: 1cm,
    box(stroke: 1pt, inset: 0.2cm,
    grid(
      align: (center + horizon, center + horizon),
      rows: 2,
      columns: string.len(),
      column-gutter: 0.2cm,
      grid.cell(string.at(0), fill: green),
      grid.cell(string.at(1)),
      grid.cell(string.at(2)),
      grid.cell(string.at(3)),
      grid.cell(string.at(4)),
      grid.cell(string.at(5)),
      [⬆],[],[],[],[],[]
    ))
  )
]

== Step 3
We get to state s1.

#align(center + horizon)[
  #grid(
    rows: 2,
    grid.cell(
      automaton(
        (
          s0: (s1: "a", s2: "b"),
          s1: (s0: "a", s2: "b"),
          s2: (s0: "b", s1: "a"),
        ),
        final: "s0",
        style: (s1: (fill: lightBlue)),
      ),
    ),
    row-gutter: 1cm,
    box(stroke: 1pt, inset: 0.2cm,
    grid(
      align: (center + horizon, center + horizon),
      rows: 2,
      columns: string.len(),
      column-gutter: 0.2cm,
      grid.cell(string.at(0), fill: green),
      grid.cell(string.at(1), fill: lightBlue),
      grid.cell(string.at(2)),
      grid.cell(string.at(3)),
      grid.cell(string.at(4)),
      grid.cell(string.at(5)),
      [],[⬆],[],[],[],[]
    ))
  )
]
