# Decomposition plan contract v1

The inventory is a JSON array of unique, nonempty source IDs. Derive it from the supplied material independently of the proposed mapping. Keep source locators with the readable inventory.

| Plan field | Expected value |
|---|---|
| version | Integer 1 |
| skill_count | Integer matching the number of proposed skills |
| skills | Objects with name, trigger, deliverable, verification, and a nonempty procedure array of steps |
| stages | Ordered objects with name and 1–3 skills. Assign each skill exactly once. Order skills within a stage if one feeds another. |
| resources | Objects with id, skill, and path. Give each inventoried ID one canonical owner and a skill-relative file destination under references/ or examples/. Record cross-references in the readable guide. |
| handoffs | Objects with from, to, and transfer. Each edge points forward in the declared order. In transfer, specify the artifact, supplied inputs, and readiness condition. Use an empty array for a single skill or independent skills. |

A template with empty arrays is a draft starting point. Paths are proposed destinations in the skills to be built. The verifier can check the format and mapped IDs. Editorial review establishes whether the inventory represents the material received, the decomposition minimizes redundancy, and the proposed workflow can run end to end.
