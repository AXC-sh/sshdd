#!/usr/bin/env bash
# Records docs/sshdd.gif, the README's main-menu tour (#64), in a throwaway home with made-up hosts.
# Tools (VHS, ttyd, static ffmpeg, chromium) in $VHS_TOOLS, default ~/.local/opt/vhs/bin.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../.." && pwd)
tools=${VHS_TOOLS:-$HOME/.local/opt/vhs/bin}
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT

mkdir -p "$work/home/.ssh"
cat > "$work/home/.ssh/config" <<'EOF'
Host web-01
    HostName 10.0.0.11
    User demo
    IdentityFile ~/.ssh/lan-shared

Host nas
    HostName 10.0.0.20
    User admin
    IdentityFile ~/.ssh/lan-shared
EOF
sed -e "s|@ROOT@|$root|g" -e "s|@HOME@|$work/home|g" "$here/menu.tape.tmpl" > "$work/menu.tape"
(cd "$work" && PATH="$tools:$PATH" VHS_NO_SANDBOX=1 vhs menu.tape)
mv "$work/sshdd.gif" "$root/docs/sshdd.gif"
echo "docs/sshdd.gif: $(du -h "$root/docs/sshdd.gif" | cut -f1)"
