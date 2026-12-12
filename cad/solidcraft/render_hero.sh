# Run in the model directory with bash render_hero.sh.
set -eu
cli=${SOLIDCRAFT_CLI:-solidcraft-cli}
coproc STUDIO { "$cli" mcp --headless --render-gpu --compact --in nodie_orb.sc --allow-path . ; }
reader=${STUDIO[0]}
writer=${STUDIO[1]}
send() {
  printf '%s\n' "$1" >&"$writer"
  IFS= read -r response <&"$reader"
  if [[ $response == *'"isError":true'* || $response == *'"jsonrpc":"2.0","error":'* ]]; then
    printf '%s\n' "$response" >&2
    exit 1
  fi
}
# The compact transport reads one JSON-RPC message per line.
settings=$(<hero_studio.json)
settings=${settings//$'\n'/ }
send "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/call\",\"params\":{\"name\":\"execute\",\"arguments\":{\"command\":\"render.start\",\"params\":$settings}}}"
job_pattern='\\"job\\":[[:space:]]*\{[[:space:]]*\\"generation\\":[[:space:]]*([0-9]+),[[:space:]]*\\"serial\\":[[:space:]]*([0-9]+),[[:space:]]*\\"session\\":[[:space:]]*([0-9]+)'
flat=${response//\\n/ }
if [[ ! $flat =~ $job_pattern ]]; then printf '%s\n' "$response" >&2; exit 1; fi
job="{\"generation\":${BASH_REMATCH[1]},\"serial\":${BASH_REMATCH[2]},\"session\":${BASH_REMATCH[3]}}"
phase_pattern='\\"phase\\":\\"([a-z_]+)\\"'
previous_phase=""
while :; do
  send "{\"jsonrpc\":\"2.0\",\"id\":2,\"method\":\"tools/call\",\"params\":{\"name\":\"execute\",\"arguments\":{\"command\":\"render.status\",\"params\":{\"job\":$job}}}}"
  if [[ ! $response =~ $phase_pattern ]]; then
    printf '%s\n' "$response" >&2
    exit 1
  fi
  phase=${BASH_REMATCH[1]}
  if [[ $phase != "$previous_phase" ]]; then printf '%s\n' "$phase"; fi
  previous_phase=$phase
  case $phase in
    completed) break ;;
    failed|cancelled) printf '%s\n' "$response" >&2; exit 1 ;;
  esac
  IFS= read -r -t 10 -u "$reader" unsolicited || :
done
send "{\"jsonrpc\":\"2.0\",\"id\":3,\"method\":\"tools/call\",\"params\":{\"name\":\"execute\",\"arguments\":{\"command\":\"render.export\",\"params\":{\"job\":$job,\"path\":\"hero_v3.png\",\"overwrite\":true}}}}"
printf '%s\n' "$response"
