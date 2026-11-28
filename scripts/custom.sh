#!/bin/bash
# =====================================================================
#  Hanaho ArcadePC Mega Cocktail -> 2 virtual gamepads for Batocera
#  Save as: /userdata/system/custom.sh   then: chmod +x /userdata/system/custom.sh
#
#  Encoder : "PS2toUSB PS2toUSB Adapter"        (all keys)
#            "PS2toUSB PS2toUSB Adapter Mouse"  (#12/#13 top-pair buttons)
#  End panels E1/E2 are wired in parallel with ML/MR, so they are
#  automatically part of Pad 1 / Pad 2.
#  Log     : /var/log/hanaho-pads.log
# =====================================================================

KBD_NAME="PS2toUSB PS2toUSB Adapter"
MOUSE_NAME="PS2toUSB PS2toUSB Adapter Mouse"
LOG=/var/log/hanaho-pads.log

# ---- Pad 1 = ML (#1-13) + E1 (#14-19, #39) + START-1 (#31) ---------
P1_HAT="kp8:hat0y:-1 kp2:hat0y:1 kp4:hat0x:-1 kp6:hat0x:1"
P1_BTN="leftctrl:south leftalt:east space:west leftshift:north z:tl x:tr c:select 1:start 3:start"   # 3 = E1-ST (#39)
P1_MOUSE="left:select right:start"          # #12 = select/hotkey, #13 = start

# ---- Pad 2 = MR (#20-30) + E2 (#33-38, #40) + START-2 (#32) --------
P2_HAT="r:hat0y:-1 f:hat0y:1 d:hat0x:-1 g:hat0x:1"
P2_BTN="a:south s:east q:west w:north e:tl leftbrace:tr rightbrace:select 2:start 4:start"           # 4 = E2-ST (#40)

OUT_CAPS="abs:hat0x abs:hat0y btn:south btn:east btn:west btn:north btn:tl btn:tr btn:select btn:start"

# /dev/input/eventX for an exact device name
findev() {
    awk -v n="N: Name=\"$1\"" '
        $0 == n { f = 1; next }
        f && /^H: Handlers=/ { match($0, /event[0-9]+/); print "/dev/input/" substr($0, RSTART, RLENGTH); exit }
        /^$/ { f = 0 }' /proc/bus/input/devices
}

# evsieve arguments for one pad
pad_args() {   # $1=hat list  $2=key-button list  $3=mouse-button list  $4=output name
    local m k rest
    for m in $1; do
        k=${m%%:*}; rest=${m#*:}                       # rest = hat0y:-1
        ARGS+=(--block "key:$k:2"
               --map yield "key:$k:1" "abs:$rest"
               --map yield "key:$k:0" "abs:${rest%:*}:0")
    done
    for m in $2; do
        k=${m%%:*}
        ARGS+=(--block "key:$k:2" --map yield "key:$k" "btn:${m#*:}")
    done
    for m in $3; do
        ARGS+=(--map yield "btn:${m%%:*}" "btn:${m#*:}")
    done
    ARGS+=(--output name="$4" device-id=ba10:ce8a $OUT_CAPS)
}

start() {
    stop
    KBD=$(findev "$KBD_NAME")
    MOUSE=$(findev "$MOUSE_NAME")
    if [ -z "$KBD" ]; then
        echo "$(date) encoder '$KBD_NAME' not found" >> "$LOG"; return 1
    fi

    # make the two virtual pads show up as joysticks only
    mkdir -p /run/udev/rules.d
    cat > /run/udev/rules.d/98-hanaho-pads.rules <<'EOF'
SUBSYSTEM=="input", KERNEL=="event*", ACTION=="add", ATTRS{name}=="Hanaho P[12]", ENV{ID_INPUT_JOYSTICK}="1", ENV{ID_INPUT_KEYBOARD}="0", ENV{ID_INPUT_KEY}="0", ENV{ID_INPUT_MOUSE}="0"
EOF
    udevadm control --reload-rules

    # grab = the raw encoder stops acting as a keyboard/mouse
    ARGS=(--input "$KBD" grab)
    [ -n "$MOUSE" ] && ARGS+=(--input "$MOUSE" grab)
    pad_args "$P1_HAT" "$P1_BTN" "$P1_MOUSE" "Hanaho P1"
    pad_args "$P2_HAT" "$P2_BTN" ""          "Hanaho P2"

    echo "$(date) starting: kbd=$KBD mouse=$MOUSE" >> "$LOG"
    nohup evsieve "${ARGS[@]}" >> "$LOG" 2>&1 &
}

stop() {
    pkill -f 'evsieve.*name=Hanaho P1' 2>/dev/null
    sleep 0.5
}

case "$1" in
    start)   start ;;
    stop)    stop ;;
    restart) start ;;
    *)       echo "usage: $0 start|stop|restart" ;;
esac
