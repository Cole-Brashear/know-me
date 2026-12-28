# Know Me

Claude forgets you between projects. Know Me fixes that. Answer three questions once, and Claude remembers what matters from every chat after that: the people in your life, what you're working on, how you like things done, and what you've already decided.

## Set it up

Open [Claude Code](https://claude.com/claude-code) and paste this:

```text
Install the Know Me skill from https://github.com/Cole-Brashear/know-me into ~/.claude/skills, then set it up for me.
```

Claude will ask permission to download and copy the files, so click **Allow** when it does. Then it asks you three questions, and that's the whole setup.

## Then just talk

You don't have to do anything else. Mention that your race is April 10, or that you hate exclamation points, and Claude saves it and tells you in one line. The next chat already knows.

If you want to steer it, say it in plain words:

| Say | What happens |
|---|---|
| "What do you know about me?" | Claude tells you, and fixes anything that's wrong. |
| "Remember this" | It saves it. |
| "Forget that" | It removes every mention. |
| "Tidy up what you know" | It merges and trims old notes, after showing you. |
| "Turn off Know Me" | It disconnects. Your notes stay put. |

## Where your information goes

Everything it saves is plain text in a folder called `know-me` in your home folder. You can open it, edit it or delete it. When you chat, Claude reads those notes the same way it reads anything you type, so they go to Anthropic as part of the conversation. They don't go anywhere else.

It's told never to save passwords, card numbers or ID numbers, and to ask before saving sensitive things you mention in passing, like a medication or money trouble. Everyday needs, like an allergy, it just saves. Those are instructions Claude follows, not a lock, so look through the folder now and then.

## What setup changes on your computer

- Creates the `know-me` folder.
- Adds one file, `~/.claude/rules/know-me.md`, so every chat reads your notes.
- Lets Claude read and edit that one folder without asking each time. This goes in `~/.claude/settings.json`, and the original is saved beside it first.

It works in Claude Code, in the terminal or the desktop app. It needs Python 3, which most Macs already have.

## Doesn't Claude already have memory?

Yes, and it's good. In Claude Code it's kept separately for each project, so what you say in one doesn't reach the others. Know Me is one memory that follows you everywhere, in files you can read.

## License

[MIT](LICENSE). Use it, change it, share it.
