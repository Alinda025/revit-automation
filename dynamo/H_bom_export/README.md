# H. Bill of materials export

The workshop needs a parts list per prefab assembly: product code, size, cut length and quantity. This tool reads the parts of the selected assemblies, rounds the lengths, groups equal parts and writes a CSV that opens directly in Excel.

These are clean, documented versions of the workflows I use in practice. Project data, client names and
company files are removed, and the logic is written so it can be read and reused.

## Files

| File | What it is |
|---|---|
| `H_bom_export_steps.dyn` | Step-by-step version: one Python node per step, so you can follow and check every step. |
| `H_bom_export_single.dyn` | Compact version: the same code in one Python node, with `# Step N` sections. |

Both files give the same result. Start with the step-by-step version to understand the logic.

## Inputs you can change

| Input | Node | Example |
|---|---|---|
| Assemblies: use the current selection | Boolean | `true` |
| Group by ("assembly" or "project") | String | `assembly` |
| Output file (.csv) | File Path | `C:\Projects\bill_of_materials.csv` |

## Fixed rules

These follow company standards and normally stay the same between projects.

| Rule | Node | Value |
|---|---|---|
| Length rounding rule (mm) | Code Block | `5` |
| Product code parameter name | Code Block | `"Product Code"` |

## Steps

1. **Collect the parts of each assembly**
2. **Read product code, size and length**
3. **Find parts without a product code**
4. **Round the cut lengths**
5. **Group equal parts and count them**
6. **Write the CSV file**

## Output

A semicolon-separated CSV (opens in Excel with Dutch/European settings) and a warning list.

## How to run

1. Open the Revit model, then open Dynamo (Manage → Dynamo).
2. Open `H_bom_export_steps.dyn`. Run mode is **Manual**.
3. Set the green input nodes, then press **Run**.
4. Read the result in the orange **Watch** node.

Tools that change the model use one Revit transaction per step, so you can undo them with Ctrl+Z.
