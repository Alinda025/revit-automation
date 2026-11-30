# F. Duct tagging tool (pyRevit)

Ducts in the active view are tagged by system with the right tag type. Short ducts and ducts that already have a tag
are skipped, and everything runs in one transaction, so one Ctrl+Z undoes the whole run.

These are clean, documented versions of the workflows I use in practice.

## Install

1. Install [pyRevit](https://github.com/pyrevitlabs/pyRevit/releases).
2. Copy the folder `AlindaAddin.extension` to a folder of your choice, for example `C:\pyRevitExtensions\`.
3. In Revit: **pyRevit → Settings → Custom Extension Directories → Add folder** and pick that folder.
4. Press **Reload**. A new tab **Alinda** appears with the button **Tag Ducts**.

## Use

1. Open a floor plan or section with ducts. Load at least one duct tag family.
2. Click **Tag Ducts** and answer the dialogs:
   - minimum duct length (mm)
   - linked models: yes or no
   - tag type for each system found in the view (for example Supply Air, Exhaust Air, Outdoor Air)
3. The output window shows how many ducts were tagged and how many were skipped.

## Steps in `script.py`

1. Ask for the options.
2. Collect the ducts in the active view (and in loaded links).
3. Skip ducts shorter than the minimum length.
4. Skip ducts that already have a tag in this view.
5. Place the tag at the duct midpoint with a 150 mm offset, in one transaction.
6. Show the summary.
