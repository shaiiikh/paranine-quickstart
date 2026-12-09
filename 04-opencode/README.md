# 04: OpenCode with Paranine models

1. Put your key in your shell, not in the config file:

   ```bash
   export P9_API_KEY="sk_p9_..."
   ```

2. Copy `opencode.jsonc` to `~/.config/opencode/opencode.jsonc` (on Windows: `%USERPROFILE%\.config\opencode\`). If you already have a config there, merge the `provider` block into it.

3. Check that it works:

   ```bash
   opencode run -m "paranine/paranine/gpt-oss-120b(high)" "Reply with the word ready"
   ```

4. Inside OpenCode, run `/models` and pick a Paranine model.

`gpt-oss-120b(high)` is the better pick for agent work. `qwen-3.8-27b` accepts images, and it is the one to use for data that must stay in Pakistan.

Each request is checked against your key's remaining credit first. If a request could cost more than what's left, you get `402 insufficient funds`, so give the key enough headroom.

Full guide: https://docs.paranine.com/docs/integrations/opencode
