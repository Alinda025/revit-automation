# B. Clash-free sewage routing

Sewage pipes have to follow the sizes from the calculation, keep a minimum slope and stay clear of beams, floors and walls. This tool builds each route from the calculation table, moves it away from clashes, creates the pipes and fittings, and then checks every connection and its eccentricity.

These are clean, documented versions of the workflows I use in practice. Project data, client names and
company files are removed, and the logic is written so it can be read and reused.

## Files

| File | What it is |
|---|---|
| `B_clash_free_routing_steps.dyn` | Step-by-step version: one Python node per step, so you can follow and check every step. |
| `B_clash_free_routing_single.dyn` | Compact version: the same code in one Python node, with `# Step N` sections. |

Both files give the same result. Start with the step-by-step version to understand the logic.

## Inputs you can change

| Input | Node | Example |
|---|---|---|
| System type (pipe system type name) | String | `Sanitary` |
| Minimum slope (%) | Number Slider | `1.0` |
| Clearance to structure (mm) | Integer Slider | `50` |
| Eccentricity tolerance (mm) | Number Slider | `2.0` |
| Calculation table (.csv) | File Path | `C:\Projects\calculation_table.csv` |

## Fixed rules

These follow company standards and normally stay the same between projects.

| Rule | Node | Value |
|---|---|---|
| Pipe type (NEN / ISSO size rules are in the table) | Code Block | `"Default"` |
| Maximum clearance steps before giving up | Code Block | `10` |

## Steps

1. **Import the calculation sizes**
2. **Generate routes with the required slope**
3. **Collect structural obstacles**
4. **Shift routes away from clashes**
5. **Create pipes and fittings**
6. **Check connections and eccentricity**
7. **Mark failures red and report**

## Output

Pipes and elbows per section, failed connections coloured red, and a connection report.

## How to run

1. Open the Revit model, then open Dynamo (Manage → Dynamo).
2. Open `B_clash_free_routing_steps.dyn`. Run mode is **Manual**.
3. Set the green input nodes, then press **Run**.
4. Read the result in the orange **Watch** node.

Tools that change the model use one Revit transaction per step, so you can undo them with Ctrl+Z.

## Note

This version routes sewage pipes. Ventilation ducts follow the same steps with `Duct.Create` and a duct type instead of a pipe type.

Example calculation table: `calculation_table_example.csv`.
