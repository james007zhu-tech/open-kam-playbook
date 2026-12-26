# Changelog

All notable changes to **Open KAM Playbook** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-26

### Added
- Portable cross-platform Agent Skill (`SKILL.md`) with parameterized commercial thresholds.
- Seven-chapter B2B KAM methodology playbook (`playbook/01-*.md` through `07-*.md`):
  - Five-stage cashflow loop & 7-day stall rule
  - Blue/Green/Gold Sheets, Dual-Chain Power Map, MEM/SPIN & LAMP 3→4 upgrade play
  - 3-tier pricing hierarchy & A/B/C split-package quoting
  - 6 Blue-Sheet churn red flags, 3 battlefield types, pre-tender defense & multi-role bid restructuring ("no freebies in bid, hold giveaways as clarification chips")
  - 24h PO chain, 5-point invoice-readiness check, AR clock, T-10d 4-in-1 month/year-end clearance & contact-turnover handover sheet
  - AI-Native autonomous patrol, end-to-end prep, "No-Result, No-Disturb" silence rule, Human-in-the-Loop boundaries & Four-Eyes principle
  - Recursive Self-Improvement (RSI) governance loop
- Ready-to-use YAML/Markdown templates (`blue-sheet.yaml`, `green-sheet.md`, `gold-sheet.yaml`, `power-map.yaml`, `pre-submit-checklist.md`).
- End-to-end fictional industrial MRO example (`examples/acme-industrial-mro.md`).
- Automated sanitization scanner (`scripts/sanitize_check.py`) with CI workflow (`.github/workflows/sanitize.yml`).
- Cross-platform skill installer (`scripts/install.sh`) for Claude Code, Codex, and Gemini.
