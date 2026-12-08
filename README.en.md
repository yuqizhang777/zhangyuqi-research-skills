# zhangyuqi Research Skills

[中文说明](README.md) · [Download v1.0.0](https://github.com/yuqizhang777/zhangyuqi-research-skills/releases/download/v1.0.0/english-paper-writing-v1.0.0.zip)

An open collection of research skills. Its first skill, **English Paper Writing** (`english-paper-writing`), helps AI assistants write readable academic prose while preserving scientific meaning.

## What it does

- Leads with a clear point and uses explicit subjects and actions.
- Connects adjacent sentences without inventing causal links.
- Organizes methods, results, and discussion around distinct paragraph purposes.
- Removes repetition and unnecessary defensive language without removing material conditions.
- Checks objects, comparisons, quantities, scope, and scientific meaning after revision.

This is an instruction-based skill, not a language model or a paid editing service. It requires no API key or additional model. Codex supports direct installation; other assistants may read `SKILL.md` manually, subject to their own integration features.

## Install

Download and extract the release ZIP. Copy the entire `skills/english-paper-writing` directory to your Codex skills directory, normally `~/.agents/skills/`. The final path should be `~/.agents/skills/english-paper-writing/SKILL.md`. Check the [official skill documentation](https://developers.openai.com/codex/skills/) for your client.

Alternatively, with Git and Python 3.9+:

```bash
git clone https://github.com/yuqizhang777/zhangyuqi-research-skills.git
cd zhangyuqi-research-skills
python scripts/install.py
```

Use `python3` on systems where required, or `py` on Windows. The installer is offline and uses only the Python standard library. `--target PATH` selects a skills parent directory; this does not change client discovery settings. Existing installations are protected by default. `--replace` backs up the old directory before replacing it and refuses linked destinations.

## Use

```text
Use $english-paper-writing to revise this section.
Make the main point clear and connect adjacent sentences.
Preserve terminology, numerical results, citations, and experimental conditions.
Provide the revised prose and a short explanation of substantive changes.

[Paste text and relevant context]
```

If the skill does not appear after installation, check your skill directory and restart the client. Do not install duplicate copies into multiple scanned directories.

See [prompt examples](examples/prompts.md), [before-and-after examples](skills/english-paper-writing/references/examples.md), and [source acknowledgments](skills/english-paper-writing/references/sources.md). Examples are illustrative and contain no reported empirical findings.

## Contribute

Use Issues or pull requests to suggest improvements. Share only material you are authorized to publish. Keep the scope focused on writing quality and fidelity; do not add experimental automation or promises about publication outcomes.

## License

MIT, copyright 2026 Zhang Yuqi. External references retain their own licenses. Authors remain responsible for factual accuracy and applicable AI disclosure requirements.
