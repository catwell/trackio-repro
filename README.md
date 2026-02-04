# Reproduce trackio issue

[This is the issue.](https://github.com/gradio-app/trackio/pull/420#issuecomment-3849175596)

To repro:

```bash
uv sync
uv run main.py
uv run trackio show
```

[I also screen recorded it.](repro.webm)
