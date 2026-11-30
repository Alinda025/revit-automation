# G. Sheet renumbering

When sheets are added or reordered, renumbering them by hand often fails because Revit does not allow two sheets with the same number at the same time. This tool sorts the sheets, gives them temporary numbers first and then the final numbers, so no conflict can happen.

These are clean, documented versions of the workflows I use in practice. Project data, client names and
company files are removed, and the logic is written so it can be read and reused.

## Files

| File | What it is |
|---|---|
| `G_sheet_renumbering_steps.dyn` | Step-by-step version: one Python node per step, so you can follow and check every step. |
| `G_sheet_renumbering_single.dyn` | Compact version: the same code in one Python node, with `# Step N` sections. |

Both files give the same result. Start with the step-by-step version to understand the logic.

## Inputs you can change

| Input | Node | Example |
|---|---|---|
| Number prefix | String | `W-` |
| Start number | Integer Slider | `1` |
| Step | Integer Slider | `1` |
| Sort by ("number" or "name") | String | `number` |
| Only sheets whose current number starts with (empty = all) | String | `` |

## Fixed rules

These follow company standards and normally stay the same between projects.

| Rule | Node | Value |
|---|---|---|
| Number of digits (company standard) | Code Block | `3` |
| Temporary prefix used during renumbering | Code Block | `"TMP-"` |

## Steps

1. **Collect and sort the sheets**
2. **Compute the new numbers**
3. **Give every sheet a temporary number**
4. **Give every sheet its final number**
5. **Check that all numbers are unique**
6. **Report old and new numbers**

## Output

Renumbered sheets and an old -> new list.

## How to run

1. Open the Revit model, then open Dynamo (Manage → Dynamo).
2. Open `G_sheet_renumbering_steps.dyn`. Run mode is **Manual**.
3. Set the green input nodes, then press **Run**.
4. Read the result in the orange **Watch** node.

Tools that change the model use one Revit transaction per step, so you can undo them with Ctrl+Z.
