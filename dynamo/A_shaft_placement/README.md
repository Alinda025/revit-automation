# A. Shaft-based element placement

Risers, sleeves and other shaft elements have to be placed in every shaft on every level. Doing this by hand is slow and easy to get wrong when the structural model changes. This tool reads the shafts from the linked structural model and places the element at the right level and offset.

These are clean, documented versions of the workflows I use in practice. Project data, client names and
company files are removed, and the logic is written so it can be read and reused.

## Files

| File | What it is |
|---|---|
| `A_shaft_placement_steps.dyn` | Step-by-step version: one Python node per step, so you can follow and check every step. |
| `A_shaft_placement_single.dyn` | Compact version: the same code in one Python node, with `# Step N` sections. |

Both files give the same result. Start with the step-by-step version to understand the logic.

## Inputs you can change

| Input | Node | Example |
|---|---|---|
| Placement family type ("Family : Type") | String | `Riser : Standard` |
| Offset from shaft wall (mm) | Integer Slider | `100` |
| Level range: from (level name) | String | `Level 0` |
| Level range: to (level name) | String | `Level 9` |
| Preview only (true = place nothing) | Boolean | `true` |

## Fixed rules

These follow company standards and normally stay the same between projects.

| Rule | Node | Value |
|---|---|---|
| Structural model: text in the link name | Code Block | `"STR"` |
| Clearance rule (mm, company standard) | Code Block | `50` |

## Steps

1. **Read shafts from the linked structural model**
2. **Select the levels in range**
3. **Compute placement points (shaft corner + offset)**
4. **Check the clearance rule**
5. **Place the family instances**
6. **Write the placement report**

## Output

Placed elements (ids) and a placement report listing flagged shafts.

## How to run

1. Open the Revit model, then open Dynamo (Manage → Dynamo).
2. Open `A_shaft_placement_steps.dyn`. Run mode is **Manual**.
3. Set the green input nodes, then press **Run**.
4. Read the result in the orange **Watch** node.

Tools that change the model use one Revit transaction per step, so you can undo them with Ctrl+Z.
