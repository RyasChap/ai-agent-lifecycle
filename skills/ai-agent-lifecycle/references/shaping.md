# Giving code a good shape

Read this before you write a new part, or when a change keeps growing special cases. Agents are quick to add one more `if`. A better shape often needs none.

## Start with the data

Write the types, tables or records first, and the functions second. For each one: who creates it, who may change it, how it's looked up most often, and when it ends. The code nearly
always follows from those four answers. If the data is wrong, clean code around it doesn't help.

**One owner for each fact.** A total that can be worked out isn't stored as well. If it has to be, because it's slow to work out, one place updates both, in one step.

## Make the wrong state impossible to write down

| You see | It allows | Use instead |
|---|---|---|
| `loading`, `error` and `data`, all optional | Loading and failed at once | One state with a name: idle, loading, failed with a reason, ready with the data |
| Two true/false flags that must agree | Four cases, of which two are nonsense | One value with the cases that exist |
| `userId` and `orderId`, both plain text | Handing over the wrong one | A type for each, made where it enters |
| An amount as a bare number | Cents added to dollars | Amount and currency together, in whole cents |
| The same list of cases in five files | A sixth case that four of them miss | One table, or a match the compiler checks for completeness |
| A start and an end that can cross | An end before the start | A start and a length |

    // Each case carries only what it needs. A new case won't build until every place handles it.
    type Upload =
      | { state: 'waiting' }
      | { state: 'sending'; percent: number }
      | { state: 'failed'; reason: string; canRetry: boolean }
      | { state: 'done'; url: string }

In Swift, Rust or Kotlin that's an enum with values or a sealed class, in Python a small dataclass for each case and `match`. No types in the language? One function that makes the thing,
checks it, and is the only way to get one.

## Check once, at the door

Outside data comes in as unknown: a request, a file, a setting, a row, another service's answer. One function at that door turns it into your own type or says exactly what's wrong. Inside,
trust the type, and leave out the repeated checks that hide where bad data came from. A cast is a promise that nobody checked.

Keep decisions apart from doing. The part that decides takes values and gives back values, so a test needs no server. The part that reads, writes and sends is thin.

## Safe to run twice

Anything that changes something will one day run twice, or stop in the middle: a retry, a second press, a crash. Ask both questions of every step.
- Look at what is there, compare it with what should be there, and do only the difference. Don't trust a note of what the last run meant to do.
- Give each request a key from the sender, and store the key with the result in the same step. The second time, hand back the first answer.
- Write to a temporary name, then rename. A half-written file never has the real name.
- What a dead run leaves behind, such as a lock or a claimed job, must be recognisable as dead: an expiry time that the owner renews, not only a name.

## Two at once

First ask whether they have to share at all. Give each one its own file, row or branch, and bring them together when reading. That beats any lock. Only when there is one real shared thing:
one writer, or a change that says "only if it's still version 7" and tries again if it isn't. A comment that says "don't run these together" stops nobody.

## Two designs, when it's hard to undo

For a choice you'll live with, sketch two that really differ, not two sizes of the same idea: the types, the main functions, who owns what. Write down what you'll judge by **before** you
look at them. Then ask of each:
- What does a caller have to know?
- What does the next likely change touch?
- What breaks at ten times the data?
- How do you get out of it?

Pick one, take the best part of the other if it still fits, and log it with `lifecycle decide`. With agents to spare, let two fresh ones sketch without seeing each other. If both come
back with the same shape, that's a good sign. If they have nothing in common, the question was unclear.

## Is it good?

- Can someone new say where a value comes from and what can change it in half a minute?
- Does a new case mean one new entry, or an edit in six files?
- Would you design it like this if you had known today's request from the start? If not, change the shape first, in its own commit, then add the request.
- Does each layer do something? One that only passes things on can go.

Boring code that's clear is a good shape. Don't build a table for two cases.
