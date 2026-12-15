#!/bin/sh
set -eu

root=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
bin="$HOME/.local/bin"
mkdir -p "$bin"
scratch=$(mktemp "$bin/.sentinel.XXXXXX")
trap 'rm -f "$scratch"' EXIT
install -m 755 "$root/sentinel" "$scratch"
"$scratch" version
mv -f "$scratch" "$bin/sentinel"

append_once() {
    mkdir -p "$(dirname -- "$1")"
    if ! grep -Fqx "$2" "$1" 2>/dev/null; then
        printf '\n%s\n' "$2" >> "$1"
    fi
}

if command -v fish >/dev/null 2>&1; then
    append_once "${XDG_CONFIG_HOME:-$HOME/.config}/fish/conf.d/sentinel.fish" 'fish_add_path "$HOME/.local/bin"'
fi
case "${SHELL##*/}" in
    fish) append_once "${XDG_CONFIG_HOME:-$HOME/.config}/fish/conf.d/sentinel.fish" 'fish_add_path "$HOME/.local/bin"' ;;
    zsh) append_once "${ZDOTDIR:-$HOME}/.zshrc" 'export PATH="$HOME/.local/bin:$PATH"' ;;
    bash)
        append_once "$HOME/.bashrc" 'export PATH="$HOME/.local/bin:$PATH"'
        for profile in "$HOME/.bash_profile" "$HOME/.bash_login" "$HOME/.profile"; do
            if [ -f "$profile" ]; then break; fi
        done
        append_once "$profile" 'export PATH="$HOME/.local/bin:$PATH"'
        ;;
    *) append_once "$HOME/.profile" 'export PATH="$HOME/.local/bin:$PATH"' ;;
esac
printf 'Installed to %s. Open a new terminal and run sentinel.\n' "$bin/sentinel"
if ! command -v git >/dev/null 2>&1; then
    printf 'Install Git and add it to PATH for history or authenticated scans.\n'
fi
