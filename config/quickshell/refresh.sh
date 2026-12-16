root=$1
old=$2
new=$3
[[ -n ${WAYLAND_DISPLAY:-} && -S ${NIRI_SOCKET:-} ]] || exit 0
[[ -f $old/shell.qml && -f $new/shell.qml ]] || exit 0
for file in "$new"/*; do
    [[ $root/${file##*/} -ef $file ]] || exit 0
done
status=0
diff -qr -- "$old" "$new" >/dev/null || status=$?
(( status == 1 )) || exit "$status"

instances() {
    local listed
    listed=$(timeout 2 quickshell list --path "$root/shell.qml" --json) || return 1
    jq -sce --arg path "$root/shell.qml" '
        if length == 0 then []
        elif length == 1 and (.[0] | type == "array") then .[0] | map(select(.config_path == $path))
        else error("Invalid Quickshell instance list") end' <<< "$listed"
}

ipc() {
    timeout 2 quickshell ipc --id "$1" call workstationConfig "$2"
}

await_refresh() {
    local instance=$1 previous=$2 stamp end=$((SECONDS + 6))
    while (( SECONDS < end )); do
        if stamp=$(ipc "$instance" stamp 2>/dev/null) && [[ $stamp =~ ^[0-9]+$ && $stamp != "$previous" ]]; then
            return 0
        fi
        sleep 0.1
    done
    return 1
}

running=$(instances) || exit 1
id=$(jq -er 'select(length == 1) | .[0].id | select(test("^[a-z0-9]+$"))' <<< "$running") || exit 0
targets=$(timeout 2 quickshell ipc --id "$id" show) || exit 1
if grep -Fxq 'target workstationConfig' <<< "$targets"; then
    before=$(ipc "$id" stamp)
    [[ $before =~ ^[1-9][0-9]*$ ]]
    ipc "$id" reload >/dev/null
    await_refresh "$id" "$before"
    exit
fi

grep -Fxq 'target workspaceStatus' <<< "$targets" || exit 0
grep -Fxq 'target pauseMenu' <<< "$targets" || exit 0
unit="workstation-quickshell-$id.service"
systemd-run --user --quiet --collect --unit="$unit" --service-type=exec \
    --property=PartOf=graphical-session.target --setenv=QT_QPA_PLATFORMTHEME=generic \
    --setenv="XDG_CONFIG_HOME=${root%/quickshell}" -- "$(command -v quickshell)"
trap 'systemctl --user stop "$unit" || true' EXIT
pid=$(systemctl --user show --value --property=MainPID "$unit")
[[ $pid =~ ^[1-9][0-9]*$ ]]

replacement() {
    instances | jq -er --arg old "$id" --argjson pid "$pid" '
        select(length == 2 and any(.id == $old)) | .[] |
        select(.pid == $pid and .id != $old) | .id | select(test("^[a-z0-9]+$"))'
}

end=$((SECONDS + 6))
while (( SECONDS < end )); do
    if next=$(replacement); then
        await_refresh "$next" ""
        [[ $(replacement) == "$next" ]]
        timeout 2 quickshell kill --id "$id"
        trap - EXIT
        exit 0
    fi
    sleep 0.1
done
exit 1
