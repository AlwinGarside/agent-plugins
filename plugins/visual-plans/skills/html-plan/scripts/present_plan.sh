#!/bin/bash

set -euo pipefail

#######################################
# Present an HTML plan to the user.
# Arguments:
#   Path or URL that points to the HTML plan.
#   Optional plan content.
#######################################
function main() {  
  if [[ "$#" -lt 1 || "$#" -gt 2 ]]; then
    usage
    exit 1
  fi

  if [[ "$1" == "--help" || "$1" == "-h" ]]; then
    usage
    return
  fi

  local regex='^(https?|ftp|file)://[-[:alnum:]+&@#/%?=~_|!:,.;]*[-[:alnum:]+&@#/%=~_|]$'
  if [[ "$1" =~ $regex ]]; then
    open_url "$1"
    echo "$1"
    return
  fi

  if [[ "$#" -eq 1 ]]; then
    echo "'$1' is not a valid URL and HTML is missing." >&2
    usage
    exit 1
  fi

  if [[ -z "$1" ]]; then
    echo "URL is empty." >&2
    usage
    exit 1
  fi

  if [[ -z "$2" ]]; then
    echo "HTML is empty." >&2
    usage
    exit 1
  fi
  
  if [[ "$(echo "$2" | wc -l)" -lt 2 ]]; then
    echo "HTML contains no newlines. Did you not escape them properly?" >&2
    exit 1
  fi

  local path="$1"
  local html="$2"

  echo "$html" > "$path"

  open_url "$path"

  echo "$path"
}

#######################################
# Print usage information.
# Arguments:
#   None
#######################################
function usage() {
  cat <<-EOF
  Usage: $0 [options] PATH HTML
         $0 [options] URL
  
  Present an HTML plan to the user.
  
  If URL is provided, the HTML plan will be presented to the user from the URL.
  If PATH and HTML are provided, the provided HTML plan will be presented to the user from PATH.
  
  Options:
    -h, --help    Show this help message and exit.
  
  Arguments:
    PATH    Path of a previously announced HTML plan.
    HTML    The plan content as an HTML string.
    URL     URL that points to the HTML plan.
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

main "$@"
