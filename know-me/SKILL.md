---
name: know-me
description: Gives Claude one lasting memory of the user, kept as plain text files on their own computer. Sets it up with three questions, then Claude remembers what matters from every later chat without being asked. Use when the user says "set up Know Me", "/know-me", "remember things about me", "stop making me repeat myself", "build me a knowledge base" or "second brain", or asks to see, fix, tidy, move or remove what Claude remembers about them.
---

# Know Me

The user should do almost nothing: answer three questions once, then forget this exists. Never show them jargon, file formats or a list of options.

Check first: if `~/.claude/rules/know-me.md` exists, it's already set up. Go to "Later".

## Set up

**1. Ask, all in one message, nothing before it but one friendly line:**

> Three quick questions. Ramble as much as you like, and skip anything.
>
> 1. What's your name, and what do you do?
> 2. What are you working on or thinking about right now?
> 3. What do you wish Claude did differently when it talks to you?

Take what they give. Don't ask follow-ups. If they'd rather hand over a resume, a bio or old notes, read that instead.

**2. Say what you're about to do, in one or two sentences:** you'll make a folder called `know-me` in their home folder, add a short note to Claude's settings so every chat reads it, and let Claude update that folder without asking each time. Ask if that's okay, and wait for a yes.

**3. Run the setup script** with the full path to this skill's folder:

```bash
python3 <this skill's folder>/scripts/setup.py
```

(`python` or `py` on Windows.) It never overwrites notes that are already there.

**4. Write what they told you** following the rules in `~/.claude/rules/know-me.md`, which you should read now. Their basics go in `me.md`. Anything with real detail, such as a project, gets its own note and a line in `index.md`.

**5. Finish with this, in your own words, and nothing more:**
- One or two lines on what you now know about them.
- "Open a new chat and ask *what do you know about me?*"
- From now on it happens by itself. They can say "remember this" or "forget that" any time.

## Later

- **"What do you know about me?"** Read the files and tell them in plain words, not as a file listing. Offer to fix anything wrong.
- **"Forget X."** Find every mention (search the whole folder), remove it, and say what you removed.
- **"Tidy up."** Merge notes that overlap, drop what's out of date, and make sure `index.md` matches the notes. Show them the list of changes and get a yes before deleting any note.
- **"Turn it off."** Run the same script with `--remove`. It disconnects Claude and leaves their notes where they are. Tell them where that is.
