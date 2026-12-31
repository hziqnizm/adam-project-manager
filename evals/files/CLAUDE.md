# Notes for this computer

The shell only allows `git`, `python`, `ls`, `cat` and `mkdir`. Commands that change folder first are refused, also inside subagents. Name the folder in the command instead:

- `git -C <folder> status`
- `python -m unittest discover -s <folder>/tests -t <folder>`
