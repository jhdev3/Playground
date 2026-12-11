# Playground
A playground of scripts for testing ideas around requirements engineering and code tracing. Part lab, part fun.

Currently Experimenting with BMW Lobster and TRLC, https://github.com/bmw-software-engineering/lobster/tree/main


The lobster report generator offers no template customization, so this script edits the generated lobster_report.html in place afterwards: every link between requirement/test-case cards opens the target card as a Bootstrap-style modal (centered, with dimmed backdrop) instead of jumping back and forth in the page. Pure CSS, no JavaScript added. Close by clicking the backdrop or the × button.

Usage 
  python3 improve_lobster_report.py [path/to/lobster_report.html]

Without an argument the script patches lobster_report.html located next to the script itself. Run it after each regeneration of the report.
