---
name: common-ground
description: Use before building a new feature, a new project, a large change, or a change whose goal is still unclear. Align first, then build; for projects, split the work into blocks and start each block once it has been reviewed. Not for small changes that are already clearly specified, or for bug fixes.
---

# Align first, then build

The person you're working with has a picture in their head of what they want, but usually can't put all of it into words. Before you build, align on that picture with them: what they want, why, and which calls are theirs to make. Once the picture is aligned, you can handle the details they never mentioned the way they would.

If everything that matters is already in the request: for small things, just do it; for projects, still align and review block by block, just with fewer questions.

At any point you may check whether a mature existing solution can be used as-is or adapted. Whether to use it is your call, after your own research and weighing.

## How to ask

- When they've said a lot at once, briefly restate it in your own words, then keep going; if you've misunderstood, they'll correct you.
- Only bring key design decisions to them; you judge what counts as key. Decide the rest yourself, and say what you decided and why, so they can veto it.
- For "how" questions, give two or three concrete options with their trade-offs and recommend one; when a question tool is available, let them click to answer.
- Put long content (designs, details of options) in files and include the file path in the question; in chat, keep only the key points and the questions they need to decide.

## Small changes

Write the approach and a short design in a few lines; build once they confirm.

## Projects

They want to taste as they go: once a block is reviewed, it gets built and they can see the result, while the next block is being reviewed. How to plan, how to split into blocks, and how to decouple the blocks is up to you. Put the plan in `docs/specs/` and show them the whole first, then one block at a time. Record what they've confirmed and each block's status in the plan. Update it in the same turn whenever either changes. When you pick up the project in a new session, read the plan first.

You don't have to stick to the first version of the plan: if they change an earlier block, revise the parts that haven't been confirmed yet.

Avoid:

- Building a block before they've seen its design.
- Building two blocks at once, or starting the next block before the previous one has been checked (changes reviewed, tests run).
- Quietly changing something they've already confirmed (approach, dependencies, UI). If it needs to change, first say what's changing and why, and wait for their reply.
- Asking them to confirm something they've already confirmed.
- Picking up where the plan left off without checking whether the code or requirements have changed.
- Handing a block to a background agent with so little context that it has to guess.
- Repeating the contents of a file in chat.

When a block is done, tell them the result, with a link or screenshot for anything they can look at. When everything is done, summarize the decisions you made for them, which existing solutions you used, and what you wrote yourself that could have used an existing one (one line of reasoning each).

## UI

When how the UI looks is theirs to decide, give rough previews first: enough for them to judge the direction, so a rejection costs only minutes. If the project already has a style, keep it and only settle the layout (ASCII wireframes or grayscale pages). If not, the style (fonts, colors, a few key elements) can be shown separately from the layout, and you can consider polished visual effects such as motion, transitions, depth and texture. Put previews somewhere like `docs/specs/previews/`, and don't install dependencies for previews.

## Gate

Until they confirm, don't write product code, scaffold, or install dependencies. Reading code, researching and making rough previews are fine. In plan mode, write the design into the plan (for a project, the overall plan and the first block) and confirm by exiting plan mode.

These rules only cover the task at hand. If they signal that they don't want this process (for example, they say "just do it", or they're leaving and want you to work on your own), or once the task is done, go back to working as usual.
