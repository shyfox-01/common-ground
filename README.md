English | [中文](README.zh-CN.md)

# common-ground

A Claude Code skill: before building anything, align with you on the picture in your head.

The name comes from "common ground" in communication theory: the shared understanding two people build before a conversation can move forward.

## The problem it solves

You have expectations about what you want built, but at the start you usually can't spell all of them out. The model is capable, so it often builds the whole thing end to end from its own reading of your request, and the result isn't what you had in mind. Starting over is expensive.

With common-ground installed, Claude aligns with you before it builds:

- It brings only the key design decisions to you. It decides the rest itself, but says what it decided and why, so you can veto it.
- Projects go block by block: once a block is reviewed it gets built and you can see it, while the next block is being reviewed.
- For UI, it shows rough previews first, just enough for you to judge the direction.
- Long content goes into files; the chat keeps only key points and the questions you need to decide.
- It checks whether a mature existing solution can be used or adapted.

Small, clearly specified changes and bug fixes don't trigger it. If you say "just do it", or that you're leaving and want it to work on its own, it drops this process and works as usual.

## Install

The English version is in `en/common-ground` and the Chinese version in `zh/common-ground`. Both skills have the same name, so install only one by copying it into `~/.claude/skills/`.

macOS / Linux:

```bash
git clone https://github.com/shyfox-01/common-ground.git
cp -r common-ground/en/common-ground ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/shyfox-01/common-ground.git
Copy-Item -Recurse common-ground\en\common-ground $HOME\.claude\skills\
```

Once installed, it triggers on its own when you start a new feature, a new project, a large change, or a request that is still unclear. You can also invoke it with `/common-ground`.

It's built for Opus and Sonnet. Haiku is officially positioned for fast, simple tasks and subagents, and in testing it never invoked the skill on its own; if Haiku is your main model, type `/common-ground` to invoke it.

## Design choices

- **State the core intent and trust the model.** The skill doesn't prescribe a process, format or way of asking. It only says what is wanted and which bad outcomes to avoid. An early version had 170+ lines of specific rules, and a review found 20+ contradictions in it; cutting it down to about 40 lines removed most of them.
- **Problems found in testing become "avoid" items, not new procedures.** For example: "Building a block before they've seen its design."

## Testing

The method and files are in [`tests/`](tests/) (written in Chinese). Real Claude Code sessions run in headless mode; when the skill asks questions, another model plays the user with a hidden "real" intent; a separate model then grades the transcripts against a checklist.

Results for the Chinese version on `claude-opus-5-5`, December 2026:

- 5 scenarios (3 should trigger, 2 shouldn't): 14 of 15 checklist items passed, 1 unclear.
- One problem was found (the model built a block the user hadn't seen a design for). After a fix, a rerun passed.

A second round followed Anthropic's official skill-creator method, testing the Chinese version on Sonnet 5.5 and Haiku 5.5:

- Triggering: 12 requests, 6 that should trigger and 6 small, clearly specified changes. Sonnet got all 12 right; Haiku triggered on none of the 6 that should.
- With vs. without the skill: across 3 project scenarios, Sonnet passed 93% of checklist items with the skill and 19% without. Without it, both models started writing code on the first step.
- Invoked manually with `/common-ground`, Haiku asked first and gave recommendations in all 3 scenarios, and wrote no code before confirmation.

Known limitations:

- Each scenario ran only once; the sample is small.
- Headless mode has no click-to-answer question tool, so that behavior wasn't tested.
- Building while reviewing, handing blocks to background agents, and the final summary were barely exercised.
- The user was played by a model, not a person.
- The English version is a translation of the Chinese one and hasn't been tested separately.

## License

[MIT](LICENSE)
