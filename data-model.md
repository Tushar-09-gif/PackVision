# Data Model

The public sample uses a simplified packaging record.

| Field | Purpose |
|---|---|
| material_code | Unique reference for a packaging record |
| brand | Generic product/brand label |
| pack_size | Net package quantity |
| container_type | Physical packaging configuration |
| cap_colour | Secondary visual identification cue |
| material_category | Material classification |
| cfb_size_mm | Secondary carton dimensions |
| qty_per_cfb | Units per carton |
| label_type | Labelling method |

## Why multiple attributes matter

A packaging identity should not depend on brand alone. A robust future identification key can combine:

**Brand + Pack Size + Packaging Characteristics + Material Code**

This is particularly important when visually similar products or multiple packaging configurations exist.
