#!/usr/bin/env python3
# *****************************************************************************
# $SAAB_LICENSE_BEGIN$
# -----------------------------------------------------------------------------
# This software code and the information contained herein is the
# property of Saab AB and must not be used, disclosed, or altered
# without Saab AB prior written consent.
#
# Copyright (C) Saab AB. All rights reserved.
# -----------------------------------------------------------------------------
# Classification
# -- Export Control: NOT EXPORT CONTROLLED
# -- Company Confidentiality: COMPANY CONFIDENTIAL
# -- Defence Secrecy: NOT CLASSIFIED
#
# $SAAB_LICENSE_END$
# -----------------------------------------------------------------------------
# IDENTIFICATION
# Tool              lobster tracing
# File Name         improve_lobster_report.py
#
# -----------------------------------------------------------------------------
# DESCRIPTION
#  Post-processor for the generated lobster_report.html. Adds pure-CSS
#  (zero JavaScript) Bootstrap-style modal behaviour: clicking a requirement
#  or test case link inside a card opens the target card as a centred modal
#  over a dimmed backdrop instead of jumping in the page.
#
#  The script is idempotent and modifies the report in place. Run it after
#  each regeneration of the report, either on the report next to this script
#  or on an explicitly given report file:
#
#     python3 improve_lobster_report.py [path/to/lobster_report.html]
#
# *****************************************************************************

import re
import sys
from pathlib import Path

STYLE_MARKER = '<style id="modal-css">'

CSS = '''
/* --- modal enhancements (injected by improve_lobster_report.py) --- */
/* The targeted item card itself becomes the modal. */
[id^="item-"]:target {
  display: block !important;
  position: fixed;
  inset: 0;
  margin: auto;
  height: -moz-fit-content;
  height: fit-content;
  width: 90%;
  max-width: 720px;
  max-height: 85vh;
  overflow-y: auto;
  z-index: 1055;
  background: #fff;
  border-radius: 0.5rem;
  box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.35);
  padding: 1rem 1.25rem;
}
/* Dark dimmed backdrop, closes the modal on click via the #close trick. */
.modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 1050;
  display: none;
  background: rgba(0, 0, 0, 0.5);
  cursor: default;
}
[id^="item-"]:target .modal-backdrop {
  display: block;
}
/* Close button in the top right corner of the modal. */
.modal-close {
  display: none;
  position: absolute;
  top: 0.35rem;
  right: 0.8rem;
  font-size: 1.75rem;
  line-height: 1;
  font-weight: 700;
  color: #6c757d;
  text-decoration: none;
  z-index: 1056;
}
.modal-close:hover {
  color: #212529;
}
[id^="item-"]:target .modal-close {
  display: block;
}
/* Lock the page scroll while a modal is open (progressive enhancement). */
body:has([id^="item-"]:target) {
  overflow: hidden;
}
'''

ANCHORS = ('<a href="#close" class="modal-backdrop" aria-label="Close"></a>'
           '<a href="#close" class="modal-close" aria-label="Close">&times;</a>')

ITEM_DIV = re.compile(r'<div class="item-[a-z]+" id="item-[0-9a-f]{40}">')

def main():
    if len(sys.argv) > 2:
        sys.exit("ERROR: too many arguments, "
                 "usage: improve_lobster_report.py [lobster_report.html]")
    if len(sys.argv) == 2:
        path = Path(sys.argv[1])
    else:
        path = Path(__file__).resolve().parent / "lobster_report.html"
    if not path.exists():
        sys.exit(f"ERROR: {path} not found")
    html = path.read_text(encoding="utf-8")

    if STYLE_MARKER in html:
        print(f"{path} is already patched, nothing to do")
        return

    if "</head>" not in html:
        sys.exit("ERROR: </head> not found in lobster_report.html")

    items = ITEM_DIV.findall(html)
    begins = html.count("<!-- begin item")
    if begins != len(items):
        sys.exit(f"ERROR: item divs found ({len(items)}) do not match "
                 f"begin item markers ({begins}), aborting without changes")

    html = html.replace("</head>",
                        STYLE_MARKER + CSS + "</style>\n</head>", 1)
    html = ITEM_DIV.sub(lambda m: m.group(0) + ANCHORS, html)

    path.write_text(html, encoding="utf-8")
    print(f"patched {len(items)} item cards "
          f"(1 style block, {2 * len(items)} close anchors)")


if __name__ == "__main__":
    main()
