# C. Product swap: Wavin ↔ Geberit

When a project changes supplier, every pipe, fitting and accessory has to be switched to the matching product of the other brand by diameter. This tool swaps the types from a mapping table and checks that every connection is still connected afterwards.

These are clean, documented versions of the workflows I use in practice. Project data, client names and
company files are removed, and the logic is written so it can be read and reused.

## Files

| File | What it is |
|---|---|
| `C_product_swap_steps.dyn` | Step-by-step version: one Python node per step, so you can follow and check every step. |
| `C_product_swap_single.dyn` | Compact version: the same code in one Python node, with `# Step N` sections. |

Both files give the same result. Start with the step-by-step version to understand the logic.

## Inputs you can change

| Input | Node | Example |
|---|---|---|
| Swap direction ("Wavin -> Geberit" or "Geberit -> Wavin") | String | `Wavin -> Geberit` |
| Systems to include (comma separated, part of system name) | String | `Sanitary, Rainwater` |
| Preview only (true = change nothing) | Boolean | `true` |

## Fixed rules

These follow company standards and normally stay the same between projects.

| Rule | Node | Value |
|---|---|---|
| Product mapping table (.csv) | File Path | `C:\Projects\product_mapping.csv` |
| Diameter equivalence rule (mm) | Code Block | `0.5` |

## Steps

1. **Load the product mapping table**
2. **Collect pipes, fittings and accessories of the systems**
3. **Look up the target type for each element**
4. **Change the types, keeping size and position**
5. **Check that every element is still connected**
6. **Mark problems red and report**

## Output

Swapped elements, unmapped and disconnected elements coloured red, and a swap report.

## How to run

1. Open the Revit model, then open Dynamo (Manage → Dynamo).
2. Open `C_product_swap_steps.dyn`. Run mode is **Manual**.
3. Set the green input nodes, then press **Run**.
4. Read the result in the orange **Watch** node.

Tools that change the model use one Revit transaction per step, so you can undo them with Ctrl+Z.

## Note

Example mapping table: `product_mapping_example.csv`. Put your own type names in it. Pipe types use the type name; fittings and accessories use `Family : Type`.
