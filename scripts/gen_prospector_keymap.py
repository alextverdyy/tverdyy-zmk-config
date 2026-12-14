#!/usr/bin/env python3
"""Generate Prospector Modo B 38-key Totem keymap header from config/base.keymap."""

from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
BASE_KEYMAP = REPO_ROOT / "config" / "base.keymap"
TOTEM_KEYMAP = REPO_ROOT / "config" / "totem.keymap"
DEFAULT_OUT = (
    Path("/home/tverdyy/.gemini/antigravity-cli/brain/cc199a84-e04b-493c-ac31-d887681c29a4")
    / "scratch"
    / "prospector-zmk-module"
    / "boards"
    / "shields"
    / "prospector_scanner"
    / "src"
    / "keymap_overlay_data.h"
)

KM_NORMAL = 0
KM_TRANS = 1
KM_MOD = 2
KM_LAYER = 3
KM_ACTION = 4

MOD_CTL = 1
MOD_ALT = 2
MOD_GUI = 4
MOD_SHF = 8

LV_SYM_RE = re.compile(r"\{(LV_SYMBOL_[A-Z0-9_]+)\}")

ALLOWED_LV_SYMBOLS = {
    "LV_SYMBOL_POWER",
    "LV_SYMBOL_CLOSE",
    "LV_SYMBOL_LOOP",
    "LV_SYMBOL_COPY",
    "LV_SYMBOL_PASTE",
    "LV_SYMBOL_UP",
    "LV_SYMBOL_DOWN",
    "LV_SYMBOL_LEFT",
    "LV_SYMBOL_RIGHT",
    "LV_SYMBOL_BACKSPACE",
    "LV_SYMBOL_NEW_LINE",
    "LV_SYMBOL_IMAGE",
    "LV_SYMBOL_PREV",
    "LV_SYMBOL_NEXT",
    "LV_SYMBOL_PLAY",
    "LV_SYMBOL_PAUSE",
    "LV_SYMBOL_MUTE",
    "LV_SYMBOL_VOLUME_MAX",
    "LV_SYMBOL_VOLUME_MID",
    "LV_SYMBOL_EYE_OPEN",
    "LV_SYMBOL_BLUETOOTH",
    "LV_SYMBOL_USB",
    "LV_SYMBOL_TRASH",
    "LV_SYMBOL_BATTERY_FULL",
    "LV_SYMBOL_WIFI",
    "LV_SYMBOL_UPLOAD",
    "LV_SYMBOL_REFRESH",
    "LV_SYMBOL_SETTINGS",
}

MACRO_TOKENS = {
    "___",
    "XXX",
    "MAGIC_SHIFT",
    "SMART_NUM",
    "NAV_LEFT",
    "NAV_RIGHT",
    "NAV_UP",
    "NAV_DOWN",
    "NAV_BSPC",
    "NAV_DEL",
    "CANCEL",
    "DSK_PREV",
    "VOL_DOWN",
    "DSK_NEXT",
    "BRI_DOWN",
    "PIN_WIN",
    "PIN_APP",
    "DSK_MGR",
    "TMUX",
    "U_MS_U",
    "U_MS_D",
    "U_MS_L",
    "U_MS_R",
    "U_WH_U",
    "U_WH_D",
    "U_WH_L",
    "U_WH_R",
    "IND_BAT",
    "IND_CON",
    "STUDIO_UL",
}

KEY_SHORT = {
    "SEMI": ";",
    "COMMA": ",",
    "DOT": ".",
    "QMARK": "?",
    "EXCL": "!",
    "AT": "@",
    "HASH": "#",
    "DLLR": "$",
    "PRCNT": "%",
    "CARET": "^",
    "AMPS": "&",
    "STAR": "*",
    "LPAR": "(",
    "RPAR": ")",
    "GRAVE": "`",
    "TILDE": "~",
    "LBKT": "[",
    "RBKT": "]",
    "LBRC": "{",
    "RBRC": "}",
    "EQUAL": "=",
    "MINUS": "-",
    "SQT": "'",
    "DQT": '"',
    "BSLH": "\\\\",
    "PIPE": "|",
    "LT": "<",
    "GT": ">",
    "PLUS": "+",
    "UNDER": "_",
    "COLON": ":",
    "FSLH": "/",
    "SPACE": "SPC",
    "RET": "{LV_SYMBOL_NEW_LINE}",
    "BSPC": "{LV_SYMBOL_BACKSPACE}",
    "DEL": "DEL",
    "TAB": "TAB",
    "ESC": "ESC",
    "INS": "INS",
    "PG_UP": "PG\\n{LV_SYMBOL_UP}",
    "PG_DN": "PG\\n{LV_SYMBOL_DOWN}",
    "PSCRN": "{LV_SYMBOL_IMAGE}",
    "C_PREV": "{LV_SYMBOL_PREV}",
    "C_NEXT": "{LV_SYMBOL_NEXT}",
    "C_VOL_UP": "{LV_SYMBOL_VOLUME_MAX}",
    "C_VOL_DN": "{LV_SYMBOL_VOLUME_MID}",
    "C_BRI_UP": "B+",
    "C_BRI_DN": "B-",
    "C_PP": "{LV_SYMBOL_PLAY}{LV_SYMBOL_PAUSE}",
    "C_MUTE": "{LV_SYMBOL_MUTE}",
    "LEFT": "{LV_SYMBOL_LEFT}",
    "DOWN": "{LV_SYMBOL_DOWN}",
    "UP": "{LV_SYMBOL_UP}",
    "RIGHT": "{LV_SYMBOL_RIGHT}",
}

MOD_HINT = {
    "LCTRL": ("C", MOD_CTL),
    "RCTRL": ("C", MOD_CTL),
    "LALT": ("A", MOD_ALT),
    "RALT": ("A", MOD_ALT),
    "LGUI": ("G", MOD_GUI),
    "RGUI": ("G", MOD_GUI),
    "LSHFT": ("S", MOD_SHF),
    "RSHFT": ("S", MOD_SHF),
}

DIRECT_MAP = {
    "___": (".", KM_TRANS, 0),
    "XXX": ("", KM_TRANS, 0),
    "MAGIC_SHIFT": ("SHF\\nRPT", KM_MOD, MOD_SHF),
    "SMART_NUM": ("NUM", KM_LAYER, 0),
    "NAV_LEFT": ("{LV_SYMBOL_LEFT}\\n<<", KM_ACTION, 0),
    "NAV_RIGHT": ("{LV_SYMBOL_RIGHT}\\n>>", KM_ACTION, 0),
    "NAV_UP": ("{LV_SYMBOL_UP}\\n^^", KM_ACTION, 0),
    "NAV_DOWN": ("{LV_SYMBOL_DOWN}\\nvv", KM_ACTION, 0),
    "NAV_BSPC": ("{LV_SYMBOL_BACKSPACE}\\nW", KM_ACTION, 0),
    "NAV_DEL": ("DL\\nW", KM_ACTION, 0),
    "CANCEL": ("{LV_SYMBOL_CLOSE}", KM_ACTION, 0),
    "DSK_PREV": ("D{LV_SYMBOL_LEFT}\\nS", KM_MOD, MOD_SHF),
    "VOL_DOWN": ("{LV_SYMBOL_VOLUME_MID}\\nG", KM_MOD, MOD_GUI),
    "DSK_NEXT": ("D{LV_SYMBOL_RIGHT}\\nA", KM_MOD, MOD_ALT),
    "BRI_DOWN": ("B-\\nC", KM_MOD, MOD_CTL),
    "PIN_WIN": ("PN\\nW", KM_ACTION, 0),
    "PIN_APP": ("PN\\nA", KM_ACTION, 0),
    "DSK_MGR": ("{LV_SYMBOL_EYE_OPEN}", KM_ACTION, 0),
    "TMUX": ("^S", KM_ACTION, 0),
    "U_MS_U": ("M\\n{LV_SYMBOL_UP}", KM_ACTION, 0),
    "U_MS_D": ("M\\n{LV_SYMBOL_DOWN}", KM_ACTION, 0),
    "U_MS_L": ("M\\n{LV_SYMBOL_LEFT}", KM_ACTION, 0),
    "U_MS_R": ("M\\n{LV_SYMBOL_RIGHT}", KM_ACTION, 0),
    "U_WH_U": ("W\\n{LV_SYMBOL_UP}", KM_ACTION, 0),
    "U_WH_D": ("W\\n{LV_SYMBOL_DOWN}", KM_ACTION, 0),
    "U_WH_L": ("W\\n{LV_SYMBOL_LEFT}", KM_ACTION, 0),
    "U_WH_R": ("W\\n{LV_SYMBOL_RIGHT}", KM_ACTION, 0),
    "IND_BAT": ("{LV_SYMBOL_BATTERY_FULL}", KM_ACTION, 0),
    "IND_CON": ("{LV_SYMBOL_WIFI}", KM_ACTION, 0),
    "STUDIO_UL": ("{LV_SYMBOL_SETTINGS}", KM_ACTION, 0),
    "&comma_morph": (",\\n;<", KM_NORMAL, 0),
    "&dot_morph": (".\\n:>", KM_NORMAL, 0),
    "&qexcl": ("?\\n!", KM_NORMAL, 0),
    "&swapper": ("{LV_SYMBOL_LOOP}", KM_ACTION, 0),
    "&ok_quit": ("{LV_SYMBOL_POWER}", KM_ACTION, 0),
    "&ok_close": ("{LV_SYMBOL_CLOSE}", KM_ACTION, 0),
    "&ok_undo": ("UND", KM_ACTION, 0),
    "&ok_redo": ("RDO", KM_ACTION, 0),
    "&ok_copy": ("{LV_SYMBOL_COPY}", KM_ACTION, 0),
    "&ok_paste": ("{LV_SYMBOL_PASTE}", KM_ACTION, 0),
    "&bt_lin": ("{LV_SYMBOL_BLUETOOTH}0\\nLN", KM_ACTION, 0),
    "&bt_mac": ("{LV_SYMBOL_BLUETOOTH}1\\nMC", KM_ACTION, 0),
    "&bt_win": ("{LV_SYMBOL_BLUETOOTH}2\\nWN", KM_ACTION, 0),
    "&bt BT_CLR": ("{LV_SYMBOL_TRASH}\\nBT", KM_ACTION, 0),
    "&bt BT_PRV": ("{LV_SYMBOL_BLUETOOTH}\\n{LV_SYMBOL_LEFT}", KM_ACTION, 0),
    "&bt BT_NXT": ("{LV_SYMBOL_BLUETOOTH}\\n{LV_SYMBOL_RIGHT}", KM_ACTION, 0),
    "&out OUT_USB": ("{LV_SYMBOL_USB}", KM_ACTION, 0),
    "&out OUT_BLE": ("{LV_SYMBOL_BLUETOOTH}", KM_ACTION, 0),
    "&bootloader": ("{LV_SYMBOL_UPLOAD}", KM_ACTION, 0),
    "&sys_reset": ("{LV_SYMBOL_REFRESH}", KM_ACTION, 0),
    "&lt_spc NAV 0": ("SPC\\nNAV", KM_LAYER, 0),
    "&lt FN RET": ("{LV_SYMBOL_NEW_LINE}\\nFN", KM_LAYER, 0),
    "&lt_bspc SYM 0": ("{LV_SYMBOL_BACKSPACE}\\nSYM", KM_LAYER, 0),
    "&tog GAME": ("GAME", KM_LAYER, 0),
    "&mo NUM": ("NUM", KM_LAYER, 0),
    "&kp LSHFT": ("SHF", KM_MOD, MOD_SHF),
    "&kp LCTRL": ("CTL", KM_MOD, MOD_CTL),
    "&kp LALT": ("ALT", KM_MOD, MOD_ALT),
}


def short_key(k: str) -> str:
    if k in KEY_SHORT:
        return KEY_SHORT[k]
    if re.fullmatch(r"N[0-9]", k):
        return k[1:]
    if k.startswith("MB"):
        return k
    if k == "LCLK":
        return "LC"
    if k == "RCLK":
        return "RC"
    if k == "MCLK":
        return "MC"
    if k == "LS(TAB)":
        return "<TB"
    if k == "LG(GRAVE)":
        return "G-`"
    return k[:4]


def tokenize_half(text: str) -> list[str]:
    words = text.split()
    tokens: list[str] = []
    i = 0
    while i < len(words):
        w = words[i]
        if w.startswith("&"):
            group = [w]
            i += 1
            while i < len(words) and not words[i].startswith("&") and words[i] not in MACRO_TOKENS:
                group.append(words[i])
                i += 1
            tokens.append(" ".join(group))
        elif w in MACRO_TOKENS:
            tokens.append(w)
            i += 1
        else:
            raise ValueError(f"Unexpected binding token {w!r} in half {text!r}")
    return tokens


def binding_to_entry(tok: str) -> tuple[str, int, int]:
    if tok in DIRECT_MAP:
        return DIRECT_MAP[tok]

    parts = tok.split()
    beh = parts[0]

    if beh == "&kp" and len(parts) == 2:
        k = parts[1]
        kind = KM_ACTION if k in {"PG_UP", "PG_DN", "PSCRN", "INS", "C_PREV", "C_NEXT", "C_VOL_UP", "C_BRI_UP", "C_PP", "C_MUTE", "RET", "TAB", "ESC", "LS(TAB)", "LG(GRAVE)"} else KM_NORMAL
        return (short_key(k), kind, 0)

    if beh in {"&hml", "&hmr"} and len(parts) == 3:
        m_lbl, m_bit = MOD_HINT[parts[1]]
        k_lbl = short_key(parts[2])
        return (f"{k_lbl}\\n{m_lbl}", KM_MOD, m_bit)

    if beh == "&sk" and len(parts) == 2:
        m_lbl, m_bit = MOD_HINT[parts[1]]
        full = {"C": "CTL", "A": "ALT", "G": "GUI", "S": "SHF"}[m_lbl]
        return (full, KM_MOD, m_bit)

    if beh == "&mkp" and len(parts) == 2:
        return (short_key(parts[1]), KM_ACTION, 0)

    if beh == "&bt" and len(parts) == 3 and parts[1] == "BT_SEL":
        return (f"{{LV_SYMBOL_BLUETOOTH}}{parts[2]}", KM_ACTION, 0)

    if beh == "&os_sel" and len(parts) == 2:
        return (parts[1].replace("OS_", ""), KM_ACTION, 0)

    raise ValueError(f"No label mapping for binding token: {tok!r}")


def parse_layers() -> list[tuple[str, list[tuple[str, int, int]]]]:
    text = BASE_KEYMAP.read_text()
    pattern = re.compile(r"^ZMK_(?:BASE|GAME)_LAYER\(\s*([A-Za-z0-9_]+)\s*,(.*?)^\)\s*$", re.M | re.S)
    matches = pattern.findall(text)
    if len(matches) != 8:
        raise RuntimeError(f"Expected 8 layers in {BASE_KEYMAP}, found {len(matches)}")

    totem_text = TOTEM_KEYMAP.read_text()
    if "&kp LC(S)" not in totem_text or "SMART_NUM" not in totem_text:
        raise RuntimeError(f"Unexpected outer keys in {TOTEM_KEYMAP}")

    parsed: list[tuple[str, list[tuple[str, int, int]]]] = []
    for name, body in matches:
        clean_lines = [re.sub(r"//.*", "", line).strip() for line in body.splitlines()]
        rows = [line for line in clean_lines if line]
        if len(rows) != 4:
            raise RuntimeError(f"Layer {name}: expected 4 rows, got {len(rows)}")

        row_halves = []
        for idx, row in enumerate(rows):
            halves = row.rstrip(",").strip().split(",")
            if len(halves) != 2:
                raise RuntimeError(f"Layer {name} row {idx}: invalid comma split: {row!r}")
            left = tokenize_half(halves[0])
            right = tokenize_half(halves[1])
            expected = 5 if idx < 3 else 2
            if len(left) != expected or len(right) != expected:
                raise RuntimeError(
                    f"Layer {name} row {idx}: expected {expected}+{expected} keys, got {len(left)}+{len(right)}"
                )
            row_halves.append((left, right))

        lt, rt = row_halves[0]
        lm, rm = row_halves[1]
        lb, rb = row_halves[2]
        lh, rh = row_halves[3]

        # Exact 38-key Totem order
        is_game = name.upper() == "GAME"
        ordered_38 = (
            lt
            + rt
            + lm
            + rm
            + ["&tog GAME" if is_game else "&kp LC(S)"]
            + lb
            + rb
            + ["&kp TAB", "&kp ESC"]
            + lh
            + rh
            + ["&mo NUM" if is_game else "SMART_NUM"]
        )
        entries = []
        for idx, tok in enumerate(ordered_38):
            if idx == 20:
                entries.append(("EXIT", KM_LAYER, 0) if is_game else ("^S", KM_ACTION, 0))
            elif idx == 31:
                entries.append(("TB", KM_ACTION, 0))
            elif idx == 32:
                entries.append(("ESC", KM_ACTION, 0))
            elif idx == 37:
                entries.append(("NUM", KM_LAYER, 0))
            else:
                entries.append(binding_to_entry(tok))

        # Verify pure ASCII outside whitelisted {LV_SYMBOL_*} placeholders
        for lbl, _, _ in entries:
            for sym in LV_SYM_RE.findall(lbl):
                if sym not in ALLOWED_LV_SYMBOLS:
                    raise ValueError(f"Unsupported LVGL symbol {sym!r} in label {lbl!r}")
            stripped = LV_SYM_RE.sub("", lbl)
            raw = stripped.replace("\\n", "\n").replace("\\\\", "\\")
            for ch in raw:
                if ch != "\n" and not (0x20 <= ord(ch) <= 0x7E):
                    raise ValueError(f"Non-ASCII char {ch!r} in label {lbl!r}")

        parsed.append((name.upper(), entries))
    return parsed


def format_c_label(lbl: str) -> str:
    """Format a label containing {LV_SYMBOL_*} tokens into a C string expression."""
    if lbl == "":
        return '""'
    parts = LV_SYM_RE.split(lbl)
    tokens: list[str] = []
    for idx, part in enumerate(parts):
        if idx % 2 == 1:
            tokens.append(part)
        elif part:
            escaped = part.replace('"', '\\"')
            tokens.append(f'"{escaped}"')
    return " ".join(tokens) if tokens else '""'


def format_c_header(layers: list[tuple[str, list[tuple[str, int, int]]]]) -> str:
    lines = [
        "/* Auto-generated by tverdyy-zmk-config/scripts/gen_prospector_keymap.py. */",
        "#pragma once",
        "",
        "#include <stdint.h>",
        "#include <lvgl.h>",
        "",
        f"#define KM_LAYER_COUNT {len(layers)}",
        "#define KM_KEY_COUNT 38",
        "",
        "enum km_key_kind {",
        "    KM_NORMAL = 0,",
        "    KM_TRANS = 1,",
        "    KM_MOD = 2,",
        "    KM_LAYER = 3,",
        "    KM_ACTION = 4,",
        "};",
        "",
        "#define KM_MOD_CTL 0x01",
        "#define KM_MOD_ALT 0x02",
        "#define KM_MOD_GUI 0x04",
        "#define KM_MOD_SHF 0x08",
        "",
        "struct km_key_entry {",
        "    const char *label;",
        "    uint8_t kind;",
        "    uint8_t mod_mask;",
        "};",
        "",
        "static const char *const km_layer_names[KM_LAYER_COUNT] = {",
        "    " + ", ".join(f'"{name}"' for name, _ in layers),
        "};",
        "",
        "static const struct km_key_entry km_layers[KM_LAYER_COUNT][KM_KEY_COUNT] = {",
    ]
    for name, entries in layers:
        lines.append(f"    /* {name} */")
        lines.append("    {")
        for idx, (lbl, kind, mod_mask) in enumerate(entries):
            c_expr = format_c_label(lbl)
            lines.append(f"        {{ {c_expr}, {kind}, 0x{mod_mask:02x} }}, /* {idx} */")
        lines.append("    },")
    lines.append("};")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT
    layers = parse_layers()
    header = format_c_header(layers)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(header)
    print(f"Generated {out_path} ({len(layers)} layers x 38 keys)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
