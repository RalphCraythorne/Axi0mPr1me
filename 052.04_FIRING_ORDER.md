# The Firing Order

The order is fixed. A step either fires or is skipped. It never moves, never merges, never changes place.

Each step does one action and changes one state.

## The 39 steps

| # | Action | State goes from -> to |
|---|---|---|
| 1 | RECEIVE | nothing -> raw input captured |
| 2 | REGISTER | raw input -> registered (id + time) |
| 3 | CONVERT | raw -> clean form |
| 4 | SPLIT | whole -> parts |
| 5 | READ | parts -> understood tokens |
| 6 | WORD | tokens -> matched terms |
| 7 | DEFINE | terms -> fixed meaning |
| 8 | NAME | items -> named things |
| 9 | PLACE | things -> placed in context |
| 10 | PACK | parts -> ten-field record |
| 11 | ORDER | records -> put in order |
| 12 | MAP | records -> drawn as a graph |
| 13 | GRID | records -> laid as a matrix |
| 14 | SEE | input -> observation |
| 15 | STATE | record -> a state |
| 16 | ACT | record -> an action |
| 17 | TRACE | record -> source chain |
| 18 | LINK | record -> linked to a dependency |
| 19 | CHANGE | record -> changed form |
| 20 | SORT | record -> put in a class |
| 21 | COMPARE | two records -> compared |
| 22 | DIFFER | two records -> difference found |
| 23 | OPERATE | operator + numbers -> operation applied |
| 24 | CALCULATE | numbers -> numeric answer |
| 25 | DEDUCE | givens -> must-follow answer |
| 26 | INFER | evidence -> likely answer |
| 27 | PREDICT | model -> future value |
| 28 | WHY | effect -> cause tested |
| 29 | CONCLUDE | parts -> final answer |
| 30 | PROVE | claim -> proof held |
| 31 | RULE | record -> rule chosen |
| 32 | CHECK | record -> pass or fail |
| 33 | AGREE | record vs record -> consistent |
| 34 | CLASH | record vs record -> conflict |
| 35 | LOG | checked record -> record-book row |
| 36 | GROUP | rows -> groups |
| 37 | INDEX | rows -> index |
| 38 | ARRANGE | rows -> organised |
| 39 | KNOW | organised -> knowledge base |

ARC ORC opens the run, fires the chosen steps in this exact order, and closes it.

## The eight blocks

| Block | Steps | From -> To |
|---|---|---|
| A Intake | 1-4 | raw becomes parts |
| B Understand | 5-9 | parts become meaning |
| C Fill | 10 | meaning becomes a record |
| D Field work | 11-20 | record becomes shaped |
| E Reason | 21-29 | records become answers |
| F Verify | 30-34 | answers become pass/fail |
| G Record | 35 | pass/fail becomes a row |
| H Collect | 36-39 | rows become knowledge |

## The count

4 + 5 + 1 + 10 + 9 + 5 + 1 + 4 = 39 steps. ARC ORC sits on top.
