Output demo/demo.gif

Set Theme { "name": "light", "background": "#ffffff", "foreground": "#1f2328", "cursor": "#1f2328", "selection": "#b6d7ff", "black": "#24292e", "red": "#cf222e", "green": "#116329", "yellow": "#9a6700", "blue": "#0969da", "magenta": "#8250df", "cyan": "#1b7c83", "white": "#6e7781", "brightBlack": "#57606a", "brightRed": "#cf222e", "brightGreen": "#116329", "brightYellow": "#9a6700", "brightBlue": "#0969da", "brightMagenta": "#8250df", "brightCyan": "#1b7c83", "brightWhite": "#24292f" }
Set Shell "bash"
Set FontSize 16
Set Width 1200
Set Height 620
Set Padding 24

Hide
Type "source .venv/bin/activate" Enter
Type "PS1='$ '" Enter
Type "clear" Enter
Show

Sleep 600ms
Type "evalgate check --results examples/results.json --thresholds examples/thresholds.json"
Enter
Sleep 3s
Type "evalgate check --results examples/results.json --thresholds examples/thresholds-strict.json"
Enter
Sleep 4s
