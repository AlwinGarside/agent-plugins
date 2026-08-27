#!/bin/bash

set -euo pipefail

#######################################
# Announce an HTML plan to the user.
# Arguments:
#   Optional PATH or URL
# Outputs:
#   Writes absolute path or URL of the plan to stdout.
# Returns:
#   0 on success, 1 on error.
#######################################
function main() {
  if [[ "$#" -gt 1 ]]; then
    usage
    exit 1
  fi

  local url="${1:-}"

  if [[ "$url" == "--help" || "$url" == "-h" ]]; then
    usage
    exit
  fi
  
  local regex='^(https?|ftp|file)://[-[:alnum:]+&@#/%?=~_|!:,.;]*[-[:alnum:]+&@#/%=~_|]$'

  if [[ -z "$url" ]]; then
    url="$(tmpdir)/plan-$(date +%s).html"
    cp "$(dirname "$__DIR__")/assets/placeholder.html" "$url"
  elif ! [[ "$url" =~ $regex ]]; then
    echo "Invalid URL: $url" >&2
    exit 1
  fi

  open_url "$url"

  echo "$url"
}

#######################################
# Print usage information.
# Arguments:
#   None
# Outputs:
#   Writes usage information to stdout.
#######################################
function usage() {
  cat <<-EOF
  Usage: $0 [PATH | URL]
  
  Announce an HTML plan to the user.
  If no PATH or URL is provided, a placeholder is created and its path returned.
  
  Options:
    -h, --help    Show this help message and exit.
  
  Arguments:
    PATH    Path that the plan will be published to.
    URL     URL that the plan will be published to.
EOF
}

#######################################
# Open a path or URL for the user.
# Arguments:
#   Path or URL.
#######################################
function open_url() {
  # `xdg-open <path>` on Linux, `open <path>` on macOS, `start <path>` on Windows.
  if [[ "$(uname)" = "Darwin" ]]; then
    open "$1"
  elif [[ "$(expr substr "$(uname -s)" 1 5)" = "Linux" ]]; then
    xdg-open "$1"
  elif [[ "$(expr substr "$(uname -s)" 1 10)" = "MINGW32_NT" || "$(expr substr "$(uname -s)" 1 10)" = "MINGW64_NT" ]]; then
    start "$1"
  else
    echo "Unsupported OS: $(uname)" >&2
    exit 1
  fi
}

#######################################
# Returns a valid temp directory.
# Arguments:
#   None
# Outputs:
#   Writes the temp directory to stdout.
#######################################
function tmpdir() {
  # Resolve the temp dir from `$TMPDIR`, falling back to `/tmp` (or `%TEMP%` on Windows)
  if [[ "$(uname)" = "Darwin" || "$(expr substr "$(uname -s)" 1 5)" = "Linux" ]]; then
    local tmpdir="${TMPDIR:-/tmp}"
  elif [[ "$(expr substr "$(uname -s)" 1 10)" = "MINGW32_NT" || "$(expr substr "$(uname -s)" 1 10)" = "MINGW64_NT" ]]; then
    local tmpdir="${TMPDIR:-%TEMP%}"
  else
    echo "Unsupported OS: $(uname)" >&2
    exit 1
  fi

  echo "${tmpdir%/}"
}

__file="${BASH_SOURCE[0]}"
__FILE__=$(
  while [ -L "${__file}" ]; do
    __link="$(readlink "${__file}")" && cd "${__file%/*}" && __file="${__link}"
  done
  cd "${__file%/*}" && echo "$(pwd)/${__file##*/}"
)
unset __file __link
export __FILE__
export __DIR__="${__FILE__%/*}"

main "$@"
