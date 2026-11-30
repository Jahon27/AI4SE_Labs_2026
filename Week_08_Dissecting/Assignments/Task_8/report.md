# Task 8 – Coding Assistant Rules

I created a custom rule in `.github/instructions/file-creation-rule.instructions.md`.

The rule requires GitHub Copilot to add the agent name and model information at the beginning of every newly created Python file.

To test the rule, I asked Copilot to create `task8_rule_test.py`. Copilot followed the instruction and added the required metadata comments. Since the model name was not disclosed, it used `Not disclosed`.

The test was successful, demonstrating that GitHub Copilot respected the custom rule.