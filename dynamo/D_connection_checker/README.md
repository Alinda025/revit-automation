# D. Connection checker for prefab assemblies

Before an assembly goes to production, every connection must be right: no open ends, the same size on both sides, reducers matching the pipes they join, and muff/spigot joints facing the flow. This tool checks all of that for the selected assemblies and colours every failure red.

These are clean, documented versions of the workflows I use in practice. Project data, client names and
company files are removed, and the logic is written so it can be read and reused.

## Files

| File | What it is |
|---|---|
| `D_connection_checker_steps.dyn` | Step-by-step version: one Python node per step, so you can follow and check every step. |
| `D_connection_checker_single.dyn` | Compact version: the same code in one Python node, with `# Step N` sections. |

Both files give the same result. Start with the step-by-step version to understand the logic.

## Inputs you can change

| Input | Node | Example |
|---|---|---|
| Assembly to check: use the current selection | Boolean | `true` |
| Position tolerance (mm) | Number Slider | `1.0` |
| Colour results | Boolean | `true` |

## Fixed rules

These follow company standards and normally stay the same between projects.

| Rule | Node | Value |
|---|---|---|
| Muff spigot rule: text in the fitting family name | Code Block | `"mof"` |
| Reducer rule: allowed size difference (mm) | Code Block | `0.5` |

## Steps

1. **Collect the elements of the assembly**
2. **Read every connector**
3. **Check open ends, sizes and positions**
4. **Check reducers against the pipes they join**
5. **Check muff and spigot direction**
6. **Colour failures red and list them**

## Output

A list of failed connections (element id + reason), coloured red in the active view.

## How to run

1. Open the Revit model, then open Dynamo (Manage → Dynamo).
2. Open `D_connection_checker_steps.dyn`. Run mode is **Manual**.
3. Set the green input nodes, then press **Run**.
4. Read the result in the orange **Watch** node.

Tools that change the model use one Revit transaction per step, so you can undo them with Ctrl+Z.

## Note

The muff/spigot check reads the connector **Description** in the fitting family. Give the muff connector a description that contains the muff keyword (default `mof`).
