# Help tune ObbyPace

The most useful feedback right now is a pair of numbers from a real course. How long did the panel predict and how long did the run take?

## Test without sharing your place

Try a flat course with a turn. In a GitHub issue include the route distances, speed, wait time, hit cost, movement device, estimated time and observed times from three clean runs. Mention any jumps or speed changes. Use invented checkpoint names if you like. Please leave private game assets, player names and account details out of the report.

## Pick a first change

Choose an item that would improve a course you actually build. Check the open issues for existing work and explain your approach before starting a large change.

| Idea | What would make it useful | How to check it |
| --- | --- | --- |
| Show cumulative split times | Compare a stopwatch reading at a checkpoint with the panel. Keep per-leg time available. | On the sample, Gold reads 2.06 s and Home reads 8.22 s. Check the return trip too. |
| Flag vertical gaps | Warn when two consecutive pads have the same X/Z but different heights. Keep the existing horizontal estimate explicit. | Try two stacked pads followed by a horizontal leg. Avoid warnings when all pads are level. |
| Reorder a checkpoint | Move a middle point up or down without rebuilding the route. | Swap two points, move one in Studio and confirm the revised route refreshes only once. |
| Measure from attachments | Let a builder place a start line precisely on the edge of a large pad. | Use WorldPosition and verify that moving or rotating the parent updates the split. |
| Compare actual playtests | Enter several measured runs and show their median alongside the estimate. | Cover zero samples, invalid times, three samples and four samples. Keep data local. |

## Development

The plugin and reusable calculator share one source file so Studio users can install it without a build step. The calculator above the plugin guard is plain Lua. Keep it free of Roblox globals.

From the project directory with Lua 5.4 and Python 3.9 or newer installed, run

```sh
lua5.4 test.lua
lua5.4 test_widget.lua
python3 make_demo.py
```

On systems where Lua 5.4 is called `lua`, use that command instead. The last command rebuilds the practice place from source. Never edit the generated XML by hand. Keep generated changes with the source change they belong to.

The fake Studio in the widget test covers interactions and subscriptions. For UI changes, also open Studio, test the narrowest dock width, move and delete a selected part, try Undo last, then close and reopen the panel. Tell us which checks you ran.

## Send a pull request

Fork the repository, create a branch, and make one focused change. Include the problem, a small example and a regression test where possible. For layout changes, a cropped screenshot helps. Feedback and code reviews are welcome even if you have no code to submit.

Contributions are distributed under the project's [MIT license](LICENSE).
