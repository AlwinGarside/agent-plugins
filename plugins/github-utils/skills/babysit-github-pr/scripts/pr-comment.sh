#!/bin/bash

set -euo pipefail

#######################################
# Main function.
# Arguments:
#   Thread ID
#   Reply body.
#######################################
main() {
  # Get options from the command line arguments
  local resolve_thread=false
  while [[ "$#" -gt 0 ]]; do
    case "$1" in
      -h|--help)
        usage
        exit 0
        ;;
      --resolve)
        resolve_thread=true
        shift
        ;;
      *)
        break
        ;;
    esac
  done

  if [[ "$#" -lt 2 ]]; then
    usage
    exit 2
  fi

  local thread_id="$1"
  local reply_body="$2"

  if [[ -z "${thread_id}" ]]; then
    fail_input 'Thread id must not be empty.'
  fi

  if [[ -z "${reply_body}" ]]; then
    fail_input 'Reply message must not be empty.'
  fi

  if ! command -v 'gh' >/dev/null 2>&1; then
    fail_api "Required command 'gh' is not available."
  fi

  reply_to_thread "${thread_id}" "${reply_body}"
  resolve_thread "${thread_id}"
}

#######################################
# Print usage information.
# Arguments:
#   None
# Outputs:
#   Writes usage information to stderr.
#######################################
function usage() {
  cat >&2 <<-EOF
  Usage: $0 [options] THREAD_ID REPLY_BODY
  
  Post REPLY_BODY to one review thread.
  
  If URL is provided, the HTML plan will be presented to the user from the URL.
  If PATH and HTML are provided, the provided HTML plan will be presented to the user from PATH.
  
  Options:
    -h, --help    Show this help message and exit.
    --resolve     Resolve the thread after posting the comment.
  
  Arguments:
    THREAD_ID     Thread ID of the GitHub PR review thread to reply to.
    REPLY_BODY    The body of the reply comment to post to the thread.
EOF
}

#######################################
# Log a message to stderr.
# Arguments:
#   Message to log.
# Outputs:
#   Writes message to stderr.
#######################################
log() {
  printf '%s\n' "$*" >&2
}

#######################################
# Fail with an API error exit code.
# Arguments:
#   Message to log.
#######################################
fail_api() {
  log "$*"
  exit 4
}

#######################################
# Fail with an input error exit code.
# Arguments:
#   Message to log.
#######################################
fail_input() {
  log "$*"
  exit 2
}

#######################################
# Reply to a GitHub PR thread.
# Arguments:
#   GitHub thread ID.
#   Body of the reply comment.
#######################################
reply_to_thread() {
  local thread_id="$1"
  local body="$2"
  local query

  # shellcheck disable=SC2016
  query='
    mutation($threadId: ID!, $body: String!) {
      addPullRequestReviewThreadReply(input: {
        pullRequestReviewThreadId: $threadId,
        body: $body
      }) {
        comment {
          id
        }
      }
    }
  '

  if ! gh api graphql \
    --field threadId="$thread_id" \
    --raw-field body="$body" \
    --raw-field query="$query" \
    --silent; then
    fail_api "Failed to reply to review thread '$thread_id'."
  fi
}

#######################################
# Resolve a GitHub PR thread.
# Arguments:
#   GitHub thread ID.
#######################################
resolve_thread() {
  local thread_id="$1"
  local query

  # shellcheck disable=SC2016
  query='
    mutation($threadId: ID!) {
      resolveReviewThread(input: {
        threadId: $threadId
      }) {
        thread {
          id
          isResolved
        }
      }
    }
  '

  if ! gh api graphql \
    --field threadId="$thread_id" \
    --raw-field query="$query" \
    --silent; then
    fail_api "Failed to resolve review thread '$thread_id'."
  fi
}

main "$@"
