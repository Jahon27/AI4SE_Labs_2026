---
name: file-creation-metadata
description: Add agent and model information to every newly created Python file.
applyTo: "**/*.py"
---

# New Python File Metadata Rule

Whenever you create a new Python file, add a comment at the very top identifying the agent and model that created it.

Use this format:

# Created by: [agent name]
# Model: [model name]

Do not invent the model name. If it is not available, write "Not disclosed".