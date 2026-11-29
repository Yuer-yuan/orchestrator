#!/usr/bin/env bash
# tmux_orchestrator.sh — Reliable local or remote-SSH tmux helper for RSI multi-agent orchestration.
#
# Usage:
#   # Local tmux:
#   ./tmux_orchestrator.sh status stageweave:0.0
#   ./tmux_orchestrator.sh compact stageweave:0.0 [wait_secs]
#   ./tmux_orchestrator.sh send stageweave:0.0 prompt.txt [--goal]
#   ./tmux_orchestrator.sh check-tmp [prefix_glob]
#
#   # Remote server tmux (over SSH ControlMaster):
#   TMUX_HOST="user@gpu-server" ./tmux_orchestrator.sh status proj:0.0
#   TMUX_HOST="user@gpu-server" ./tmux_orchestrator.sh compact proj:0.0 90
#   TMUX_HOST="user@gpu-server" ./tmux_orchestrator.sh send proj:0.0 prompt.txt --goal

set -euo pipefail

TMUX_HOST="${TMUX_HOST:-}"

run_tmux() {
  if [[ -n "$TMUX_HOST" ]]; then
    ssh -o BatchMode=yes "$TMUX_HOST" "$(printf '%q ' tmux "$@")"
  else
    tmux "$@"
  fi
}

cmd="${1:-help}"
shift || true

case "$cmd" in
  status)
    target="${1:?Usage: $0 status <session:win.pane> [lines]}"
    lines="${2:-10}"
    run_tmux capture-pane -t "$target" -p -S "-${lines}"
    ;;

  compact)
    target="${1:?Usage: $0 compact <session:win.pane> [max_wait_secs]}"
    max_wait="${2:-90}"
    echo "[orchestrator] Sending /compact to $target (host=${TMUX_HOST:-local})..."
    run_tmux send-keys -t "$target" Escape
    sleep 0.3
    run_tmux send-keys -t "$target" -l "/compact"
    sleep 0.3
    run_tmux send-keys -t "$target" Enter
    sleep 0.5
    run_tmux send-keys -t "$target" Enter

    elapsed=0
    while (( elapsed < max_wait )); do
      sleep 2
      elapsed=$((elapsed + 2))
      out="$(run_tmux capture-pane -t "$target" -p -S -6 || true)"
      if echo "$out" | grep -q "Ready" && ! echo "$out" | grep -q "Compacting"; then
        echo "[orchestrator] $target compacted and Ready (${elapsed}s)."
        echo "$out" | tail -n 5
        exit 0
      fi
    done
    echo "[orchestrator] WARNING: $target did not return to Ready within ${max_wait}s." >&2
    run_tmux capture-pane -t "$target" -p -S -8
    exit 1
    ;;

  send)
    target="${1:?Usage: $0 send <session:win.pane> <prompt_file_or_dash> [--goal]}"
    src="${2:?Provide prompt file path or '-' for stdin}"
    extra="${3:-}"
    buf="rsi_orch_$$"

    # Flatten embedded newlines into single spaces for TUI single-prompt reliability
    # unless user explicitly passes raw multi-line via file; load-buffer avoids shell escaping issues.
    if [[ "$src" == "-" ]]; then
      payload="$(cat)"
    else
      payload="$(cat "$src")"
    fi
    # Strip trailing newlines so Enter submits cleanly once.
    payload="$(printf '%s' "$payload" | tr '\n' ' ' | sed 's/  */ /g; s/^ //; s/ $//')"

    if [[ -n "$TMUX_HOST" ]]; then
      printf '%s' "$payload" | ssh -o BatchMode=yes "$TMUX_HOST" "tmux load-buffer -b $buf - && tmux paste-buffer -d -b $buf -t $(printf '%q' "$target")"
    else
      printf '%s' "$payload" | tmux load-buffer -b "$buf" -
      tmux paste-buffer -d -b "$buf" -t "$target"
    fi

    sleep 0.3
    run_tmux send-keys -t "$target" Enter
    if [[ "$extra" == "--goal" ]]; then
      # Codex slash-command autocomplete sometimes requires a second Enter to confirm /goal
      sleep 1.0
      run_tmux send-keys -t "$target" Enter
    fi

    sleep 2
    echo "[orchestrator] Post-send capture of $target:"
    run_tmux capture-pane -t "$target" -p -S -12
    ;;

  check-tmp)
    # Read-only audit of /tmp (or /private/tmp on macOS) for stale experiment scratch
    tmp_dir="/tmp"
    [[ -d "/private/tmp" ]] && tmp_dir="/private/tmp"
    echo "[orchestrator] Largest entries in $tmp_dir (read-only):"
    if [[ -n "$TMUX_HOST" ]]; then
      ssh -o BatchMode=yes "$TMUX_HOST" "du -sh /tmp/* 2>/dev/null | sort -hr | head -25"
    else
      du -sh "${tmp_dir}"/* 2>/dev/null | sort -hr | head -25
    fi
    ;;

  help|*)
    sed -n '2,15p' "$0"
    ;;
esac
