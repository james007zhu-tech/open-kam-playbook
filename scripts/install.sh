#!/usr/bin/env bash
set -euo pipefail

# Open KAM Playbook — Cross-Platform Agent Skill Installer
# Installs SKILL.md, playbook/, templates/, and examples/ for Claude Code, Codex, and Gemini.

SKILL_NAME="open-kam-playbook"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

INSTALL_CLAUDE=false
INSTALL_CODEX=false
INSTALL_GEMINI=false

usage() {
  cat <<EOF
Usage: bash scripts/install.sh [OPTIONS]

Install the ${SKILL_NAME} Agent Skill into local AI coding/agent platforms.
With no flags, installs to all three platforms (Claude Code, Codex, Gemini).

Options:
  --claude    Install to ~/.claude/skills/${SKILL_NAME}
  --codex     Install to ~/.agents/skills/${SKILL_NAME}
  --gemini    Install to ~/.gemini/skills/${SKILL_NAME}
  -h, --help  Show this help message
EOF
}

if [ "$#" -eq 0 ]; then
  INSTALL_CLAUDE=true
  INSTALL_CODEX=true
  INSTALL_GEMINI=true
else
  for arg in "$@"; do
    case "$arg" in
      --claude) INSTALL_CLAUDE=true ;;
      --codex)  INSTALL_CODEX=true ;;
      --gemini) INSTALL_GEMINI=true ;;
      -h|--help) usage; exit 0 ;;
      *) echo "Unknown option: $arg" >&2; usage; exit 1 ;;
    esac
  done
fi

if [ ! -f "${REPO_ROOT}/SKILL.md" ]; then
  echo "Error: SKILL.md not found in ${REPO_ROOT}" >&2
  exit 1
fi

install_to() {
  local target_dir="$1"
  local label="$2"
  mkdir -p "${target_dir}"
  cp "${REPO_ROOT}/SKILL.md" "${target_dir}/SKILL.md"
  rm -rf "${target_dir}/playbook" "${target_dir}/templates" "${target_dir}/examples"
  cp -R "${REPO_ROOT}/playbook" "${target_dir}/playbook"
  cp -R "${REPO_ROOT}/templates" "${target_dir}/templates"
  cp -R "${REPO_ROOT}/examples" "${target_dir}/examples"
  echo "[OK] Installed ${SKILL_NAME} for ${label} -> ${target_dir}"
}

if [ "${INSTALL_CLAUDE}" = true ]; then
  install_to "${HOME}/.claude/skills/${SKILL_NAME}" "Claude Code"
fi

if [ "${INSTALL_CODEX}" = true ]; then
  install_to "${HOME}/.agents/skills/${SKILL_NAME}" "Codex"
fi

if [ "${INSTALL_GEMINI}" = true ]; then
  install_to "${HOME}/.gemini/skills/${SKILL_NAME}" "Gemini"
fi

echo "Done."
