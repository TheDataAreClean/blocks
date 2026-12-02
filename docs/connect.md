---
title: Connect your tools
description: Use blocks from an assistant that reads plugins or connectors, or download the skills as one file.
cta: Set it up first, then connect your tools.
order: 3
---
# Connect your tools

The guided setup works in any chat app with no install. If your assistant can also add a plugin or a connector, there are three more ways to get the same skills. All three are read-only and need no account.

## A plugin, for tools that read the Agent Skills format
In a coding assistant that supports plugins, add the library and install it:

```
/plugin marketplace add TheDataAreClean/blocks
/plugin install blocks@blocks
```

Every skill is then available by name. Start with `setup`.

## A connector, for chat apps
Add a custom connector (some apps call it a plugin or an MCP server) with this address and no sign-in:

```
https://mcp.blocks.thedataareclean.com/mcp
```

It offers three read-only tools: `list_skills` finds skills by job, `get_skill` returns one skill in full, and `get_setup` returns the setup guide. Ask "which blocks skill would help me proofread this?" and it looks one up. It cannot see your files or your profile, and it stores nothing.

## One file
[`blocks-skills.zip`](/blocks-skills.zip) holds every skill in the open Agent Skills format, one folder each, for any tool that loads skills from a folder. [`skills.json`](/skills.json) lists them with their versions and review dates.

## What none of these include
Your `profile.md` and your lessons. They stay with you, and are never part of the plugin, the connector or the zip. Skills that need a profile ask for it the first time you use them.
