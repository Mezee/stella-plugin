#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  ./scripts/install_stella_plugin.sh [--source /path/to/stella-plugin] [--skip-quality-check]
  ./scripts/install_stella_plugin.sh --repo https://github.com/OWNER/REPO.git [--skip-quality-check]

Options:
  --source PATH                 Install from an existing local repo checkout.
  --repo URL                    Clone or update the repo from a git remote before installing.
  --managed-root PATH           Working directory for the managed install.
                                Default: $HOME/.local/share/stella-cli
  --plugin-root PATH            Codex plugin install directory.
                                Default: $HOME/plugins
  --marketplace PATH            Codex marketplace manifest path.
                                Default: $HOME/.agents/plugins/marketplace.json
  --codex-hooks PATH            Codex hooks config path.
                                Default: $HOME/.codex/hooks.json
  --claude-marketplace-root PATH
                                Claude marketplace install root.
                                Default: $HOME/.claude/plugins/marketplaces/stella-marketplace
  --claude-settings PATH        Claude settings file.
                                Default: $HOME/.claude/settings.json
  --codex-only                  Install only the Codex wrapper.
  --claude-only                 Install only the Claude wrapper.
  --all                         Install both Codex and Claude wrappers.
  --skip-quality-check          Skip the repeatable STELLA quality harness.
  --help                        Show this message.

Examples:
  ./scripts/install_stella_plugin.sh
  ./scripts/install_stella_plugin.sh --source "$HOME/code/stella-plugin" --all
  ./scripts/install_stella_plugin.sh --repo https://github.com/Mezee/stella-plugin.git --claude-only
EOF
}

if [[ -n "${BASH_SOURCE[0]-}" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  DEFAULT_SOURCE_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
else
  SCRIPT_DIR=""
  DEFAULT_SOURCE_DIR=""
fi

SOURCE_DIR=""
REPO_URL=""
MANAGED_ROOT="${HOME}/.local/share/stella-cli"
PLUGIN_ROOT="${HOME}/plugins"
MARKETPLACE_PATH="${HOME}/.agents/plugins/marketplace.json"
CODEX_HOOKS_PATH="${HOME}/.codex/hooks.json"
CLAUDE_MARKETPLACE_ROOT="${HOME}/.claude/plugins/marketplaces/stella-marketplace"
CLAUDE_SETTINGS_PATH="${HOME}/.claude/settings.json"
SKIP_QUALITY_CHECK=0
INSTALL_MODE="auto"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --source)
      SOURCE_DIR="$2"
      shift 2
      ;;
    --repo)
      REPO_URL="$2"
      shift 2
      ;;
    --managed-root)
      MANAGED_ROOT="$2"
      shift 2
      ;;
    --plugin-root)
      PLUGIN_ROOT="$2"
      shift 2
      ;;
    --marketplace)
      MARKETPLACE_PATH="$2"
      shift 2
      ;;
    --codex-hooks)
      CODEX_HOOKS_PATH="$2"
      shift 2
      ;;
    --claude-marketplace-root)
      CLAUDE_MARKETPLACE_ROOT="$2"
      shift 2
      ;;
    --claude-settings)
      CLAUDE_SETTINGS_PATH="$2"
      shift 2
      ;;
    --codex-only)
      INSTALL_MODE="codex-only"
      shift
      ;;
    --claude-only)
      INSTALL_MODE="claude-only"
      shift
      ;;
    --all)
      INSTALL_MODE="all"
      shift
      ;;
    --skip-quality-check)
      SKIP_QUALITY_CHECK=1
      shift
      ;;
    --help|-h)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required." >&2
  exit 1
fi

if [[ -n "${REPO_URL}" && -n "${SOURCE_DIR}" ]]; then
  echo "Use either --source or --repo, not both." >&2
  exit 1
fi

detect_claude() {
  [[ -d "${HOME}/.claude" || -d "${HOME}/.claude/plugins" || -f "${CLAUDE_SETTINGS_PATH}" ]]
}

case "${INSTALL_MODE}" in
  auto)
    INSTALL_CODEX=1
    if detect_claude; then
      INSTALL_CLAUDE=1
      CLAUDE_MODE_NOTE="Claude detected locally. Installing both wrappers."
    else
      INSTALL_CLAUDE=0
      CLAUDE_MODE_NOTE="Claude not detected locally. Installing Codex wrapper only. Use --all or --claude-only to provision Claude explicitly."
    fi
    ;;
  codex-only)
    INSTALL_CODEX=1
    INSTALL_CLAUDE=0
    CLAUDE_MODE_NOTE="Skipping Claude wrapper because --codex-only was passed."
    ;;
  claude-only)
    INSTALL_CODEX=0
    INSTALL_CLAUDE=1
    CLAUDE_MODE_NOTE="Skipping Codex wrapper because --claude-only was passed."
    ;;
  all)
    INSTALL_CODEX=1
    INSTALL_CLAUDE=1
    CLAUDE_MODE_NOTE="Installing both Codex and Claude wrappers because --all was passed."
    ;;
  *)
    echo "Unsupported install mode: ${INSTALL_MODE}" >&2
    exit 1
    ;;
esac

if [[ -n "${REPO_URL}" ]]; then
  if ! command -v git >/dev/null 2>&1; then
    echo "git is required when using --repo." >&2
    exit 1
  fi

  SOURCE_DIR="${MANAGED_ROOT}/repo"
  mkdir -p "${MANAGED_ROOT}"
  if [[ -d "${SOURCE_DIR}/.git" ]]; then
    echo "Updating existing STELLA source checkout at ${SOURCE_DIR}"
    git -C "${SOURCE_DIR}" fetch --tags origin
    git -C "${SOURCE_DIR}" pull --ff-only origin "$(git -C "${SOURCE_DIR}" rev-parse --abbrev-ref HEAD)"
  else
    echo "Cloning STELLA source into ${SOURCE_DIR}"
    rm -rf "${SOURCE_DIR}"
    git clone "${REPO_URL}" "${SOURCE_DIR}"
  fi
fi

if [[ -z "${SOURCE_DIR}" ]]; then
  SOURCE_DIR="${DEFAULT_SOURCE_DIR}"
fi

if [[ ! -f "${SOURCE_DIR}/pyproject.toml" ]]; then
  echo "Could not find pyproject.toml in source dir: ${SOURCE_DIR}" >&2
  exit 1
fi

if [[ ! -f "${SOURCE_DIR}/plugins/stella/.codex-plugin/plugin.json" ]]; then
  echo "Could not find the Codex plugin manifest in: ${SOURCE_DIR}/plugins/stella" >&2
  exit 1
fi

if [[ ! -f "${SOURCE_DIR}/plugins/stella/.claude-plugin/plugin.json" ]]; then
  echo "Could not find the Claude plugin manifest in: ${SOURCE_DIR}/plugins/stella" >&2
  exit 1
fi

if [[ ! -f "${SOURCE_DIR}/.claude-plugin/marketplace.json" ]]; then
  echo "Could not find the Claude marketplace manifest in: ${SOURCE_DIR}/.claude-plugin/marketplace.json" >&2
  exit 1
fi

if [[ ! -f "${SOURCE_DIR}/plugins/stella/hooks/hooks.json" ]]; then
  echo "Could not find the Codex hooks template in: ${SOURCE_DIR}/plugins/stella/hooks/hooks.json" >&2
  exit 1
fi

echo "Installing from source: ${SOURCE_DIR}"
echo "${CLAUDE_MODE_NOTE}"

PYTHON_BIN="$(command -v python3)"
VENV_DIR="${MANAGED_ROOT}/.venv"
LOCAL_BIN_DIR="${HOME}/.local/bin"
CODEX_PLUGIN_DEST="${PLUGIN_ROOT}/stella"
CLAUDE_PLUGIN_DEST="${CLAUDE_MARKETPLACE_ROOT}/plugins/stella"
CLAUDE_MARKETPLACE_DEST="${CLAUDE_MARKETPLACE_ROOT}/.claude-plugin/marketplace.json"

mkdir -p "${MANAGED_ROOT}" "${LOCAL_BIN_DIR}"

if [[ ! -x "${VENV_DIR}/bin/python" ]]; then
  echo "Creating virtualenv at ${VENV_DIR}"
  "${PYTHON_BIN}" -m venv "${VENV_DIR}"
fi

echo "Installing STELLA Python package"
"${VENV_DIR}/bin/pip" install --upgrade pip setuptools wheel >/dev/null
"${VENV_DIR}/bin/pip" install -e "${SOURCE_DIR}"

echo "Installing stella launcher"
cat > "${LOCAL_BIN_DIR}/stella" <<EOF
#!/usr/bin/env bash
exec "${VENV_DIR}/bin/stella" "\$@"
EOF
chmod +x "${LOCAL_BIN_DIR}/stella"

install_codex() {
  echo "Installing Codex wrapper into ${CODEX_PLUGIN_DEST}"
  mkdir -p "${PLUGIN_ROOT}" "$(dirname "${MARKETPLACE_PATH}")" "$(dirname "${CODEX_HOOKS_PATH}")"
  rsync -a --delete "${SOURCE_DIR}/plugins/stella/" "${CODEX_PLUGIN_DEST}/"

  echo "Updating Codex marketplace manifest at ${MARKETPLACE_PATH}"
  MARKETPLACE_PATH_ENV="${MARKETPLACE_PATH}" python3 - <<'PY'
import json
import os
from pathlib import Path

marketplace_path = Path(os.environ["MARKETPLACE_PATH_ENV"])
marketplace_path.parent.mkdir(parents=True, exist_ok=True)

if marketplace_path.exists():
    data = json.loads(marketplace_path.read_text(encoding="utf-8"))
else:
    data = {
        "name": "local-plugins",
        "interface": {"displayName": "Local Plugins"},
        "plugins": [],
    }

data.setdefault("name", "local-plugins")
data.setdefault("interface", {})
data["interface"].setdefault("displayName", "Local Plugins")
plugins = data.setdefault("plugins", [])

entry = {
    "name": "stella",
    "source": {"source": "local", "path": "./plugins/stella"},
    "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
    "category": "Productivity",
}

for index, plugin in enumerate(plugins):
    if plugin.get("name") == "stella":
        plugins[index] = entry
        break
else:
    plugins.append(entry)

marketplace_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
PY

  echo "Updating Codex hook config at ${CODEX_HOOKS_PATH}"
  CODEX_HOOKS_PATH_ENV="${CODEX_HOOKS_PATH}" CODEX_PLUGIN_DEST_ENV="${CODEX_PLUGIN_DEST}" python3 - <<'PY'
import json
import os
from pathlib import Path

hooks_path = Path(os.environ["CODEX_HOOKS_PATH_ENV"])
plugin_dest = Path(os.environ["CODEX_PLUGIN_DEST_ENV"])
hooks_path.parent.mkdir(parents=True, exist_ok=True)

if hooks_path.exists():
    data = json.loads(hooks_path.read_text(encoding="utf-8"))
else:
    data = {"hooks": {}}

command = f'python3 "{plugin_dest / "hooks" / "validate_stella_bash.py"}"'
hooks = data.setdefault("hooks", {})

def upsert(event_name: str, status_message: str) -> None:
    desired = {
        "matcher": "Bash",
        "hooks": [
            {
                "type": "command",
                "command": command,
                "statusMessage": status_message,
            }
        ],
    }
    entries = hooks.setdefault(event_name, [])
    for index, entry in enumerate(entries):
        for hook in entry.get("hooks", []):
            if hook.get("command") == command:
                entries[index] = desired
                return
    entries.append(desired)

upsert("PreToolUse", "STELLA validation reminder")
upsert("PostToolUse", "Checking STELLA validation flow")

hooks_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
PY
}

install_claude() {
  echo "Installing Claude wrapper into ${CLAUDE_PLUGIN_DEST}"
  mkdir -p "$(dirname "${CLAUDE_MARKETPLACE_DEST}")" "${CLAUDE_MARKETPLACE_ROOT}/plugins" "$(dirname "${CLAUDE_SETTINGS_PATH}")"
  rsync -a --delete "${SOURCE_DIR}/plugins/stella/" "${CLAUDE_PLUGIN_DEST}/"
  cp "${SOURCE_DIR}/.claude-plugin/marketplace.json" "${CLAUDE_MARKETPLACE_DEST}"

  echo "Updating Claude settings at ${CLAUDE_SETTINGS_PATH}"
  CLAUDE_SETTINGS_PATH_ENV="${CLAUDE_SETTINGS_PATH}" python3 - <<'PY'
import json
import os
from pathlib import Path

settings_path = Path(os.environ["CLAUDE_SETTINGS_PATH_ENV"])
settings_path.parent.mkdir(parents=True, exist_ok=True)

if settings_path.exists():
    data = json.loads(settings_path.read_text(encoding="utf-8"))
else:
    data = {}

enabled = data.setdefault("enabledPlugins", {})
enabled["stella@stella-marketplace"] = True

settings_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
PY
}

if [[ "${INSTALL_CODEX}" -eq 1 ]]; then
  install_codex
else
  echo "Skipping Codex wrapper installation."
fi

if [[ "${INSTALL_CLAUDE}" -eq 1 ]]; then
  install_claude
else
  echo "Skipping Claude wrapper installation."
fi

echo "Running smoke checks"
"${LOCAL_BIN_DIR}/stella" --version
"${LOCAL_BIN_DIR}/stella" chart natal \
  --name "Avery Example" \
  --date 1990-06-15 \
  --time 14:30 \
  --lat 40.7128 \
  --lng -74.0060 \
  --tz America/New_York \
  --compact >/dev/null

if [[ "${SKIP_QUALITY_CHECK}" -eq 0 && -f "${SOURCE_DIR}/scripts/check_stella_plugin_quality.py" ]]; then
  echo "Running plugin quality harness"
  PATH="${LOCAL_BIN_DIR}:${PATH}" "${PYTHON_BIN}" "${SOURCE_DIR}/scripts/check_stella_plugin_quality.py"
else
  echo "Skipping plugin quality harness"
fi

if [[ ":${PATH}:" != *":${LOCAL_BIN_DIR}:"* ]]; then
  echo
  echo "Install complete, but ${LOCAL_BIN_DIR} is not on your PATH in this shell."
  echo "Add this to your shell config if needed:"
  echo "  export PATH=\"${LOCAL_BIN_DIR}:\$PATH\""
fi

echo
echo "STELLA is installed."
echo "Restart Codex or Claude Code to pick up updated plugin metadata if either app is already running."
