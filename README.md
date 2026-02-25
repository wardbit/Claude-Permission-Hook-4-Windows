# Claude Permission Hook for Windows

Add Windows desktop notifications to Claude Code. Get system alerts when permission requests, status updates, or task completions occur.

## Features

- 📢 **Permission Request Notifications** - Get alerted when Claude Code needs to execute sensitive operations
- 🔔 **Status Update Notifications** - Receive various status update alerts
- ✅ **Task Completion Notifications** - Know when tasks are done without constantly checking

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/wardbit/Claude-Permission-Hook-4-Windows.git
cd Claude-Permission-Hook-4-Windows
```

### 2. Install Dependencies

Install using [uv](https://github.com/astral-sh/uv):

```bash
# Create virtual environment and install dependencies
uv venv
uv sync
```

If you don't have uv installed yet:

```bash
# Install uv using pip
pip install uv

# Or use the official installation script (recommended)
# Windows PowerShell:
irm https://astral.sh/uv/install.ps1 | iex

# Linux/Mac:
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 3. Configure Claude Code Hook

Edit `~/.claude/settings.json` (Windows: `C:\Users\YourUsername\.claude\settings.json`), add the following configuration:

**Note**: Replace `/path/to/your/script` with the actual project path (e.g., `E:\project\notice` on Windows)

```json
{
  "hooks": {
    "Notification": [
      {
        "hooks": [
          {
            "command": "uv run --project /path/to/your/script python /path/to/your/script/main.py --title \"Claude Code\" New status...",
            "type": "command"
          }
        ],
        "matcher": "permission_prompt|idle_prompt|auth_success|elicitation_dialog"
      }
    ],
    "PermissionRequest": [
      {
        "hooks": [
          {
            "command": "uv run --project /path/to/your/script python /path/to/your/script/main.py --title \"Claude Code\" Authorization required...",
            "type": "command"
          }
        ],
        "matcher": "Task|TaskOutput|Bash|Glob|Grep|ExitPlanMode|Read|Edit|Write|NotebookEdit|WebFetch|TodoWrite|WebSearch|KillShell|AskUserQuestion|Skill|EnterPlanMode|MCPSearch"
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "command": "uv run --project /path/to/your/script python /path/to/your/script/main.py --title \"Claude Code\" Task completed",
            "type": "command"
          }
        ]
      }
    ]
  }
}
```

#### Windows Configuration Example

On Windows, the path format should look like this:

```json
{
  "hooks": {
    "Notification": [
      {
        "hooks": [
          {
            "command": "uv run --project E:\\project\\notice python E:\\project\\notice\\main.py --title \"Claude Code\" New status...",
            "type": "command"
          }
        ],
        "matcher": "permission_prompt|idle_prompt|auth_success|elicitation_dialog"
      }
    ],
    "PermissionRequest": [
      {
        "hooks": [
          {
            "command": "uv run --project E:\\project\\notice python E:\\project\\notice\\main.py --title \"Claude Code\" Authorization required...",
            "type": "command"
          }
        ],
        "matcher": "Task|TaskOutput|Bash|Glob|Grep|ExitPlanMode|Read|Edit|Write|NotebookEdit|WebFetch|TodoWrite|WebSearch|KillShell|AskUserQuestion|Skill|EnterPlanMode|MCPSearch"
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "command": "uv run --project E:\\project\\notice python E:\\project\\notice\\main.py --title \"Claude Code\" Task completed",
            "type": "command"
          }
        ]
      }
    ]
  }
}
```

## Hook Types

| Hook Type | Trigger Event | Description |
|-----------|--------------|-------------|
| **Notification** | Permission prompts, idle prompts, authentication success, etc. | System status update notifications |
| **PermissionRequest** | Executing various tool operations | Alert when user authorization is needed |
| **Stop** | Session ends | Task completion notification |

## Testing

After configuration, restart Claude Code. You should receive desktop notifications in the following situations:

1. When Claude Code needs to execute a tool operation
2. When a permission request is received
3. When a session/task completes

## Manual Testing

You can also test the notification function directly:

```bash
uv run python main.py "This is a test message"
```

Or specify a custom title:

```bash
uv run python main.py --title "Test Title" "This is a test message"
```

## Troubleshooting

### Notifications Not Appearing

1. **Check Windows Notification Settings**
   - Go to「Settings」→「System」→「Notifications and actions」
   - Ensure「Get notifications from apps and other senders」is enabled

2. **Check Claude Code Settings**
   - Verify `~/.claude/settings.json` path is correct
   - Check that the project path in the command is correct

3. **Check Claude Code Logs**
   - If the hook execution fails, Claude Code will output error messages

### uv Command Execution Fails

1. Ensure uv is properly installed
2. Confirm virtual environment is created (check if `.venv` directory exists)
3. Try running the command manually to test: `uv run python main.py "test"`

## Requirements

- Python 3.12+
- uv (package manager)
- plyer 2.1.0+ (desktop notification library)

## License

MIT License

## Contributing

Issues and Pull Requests are welcome!
