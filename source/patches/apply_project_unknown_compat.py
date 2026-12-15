#!/usr/bin/env python3
"""Apply targeted Minecraft 1.21.11 / GeckoLib 5.4.6 source fixes."""
from __future__ import annotations

import re
import sys
from pathlib import Path


def replace_required(root: Path, path: Path, old: str, new: str, *, minimum: int = 1) -> None:
    source = path.read_text(encoding="utf-8")
    count = source.count(old)
    if count < minimum:
        raise SystemExit(
            f"Expected at least {minimum} occurrence(s) of {old!r} in {path}, found {count}."
        )
    path.write_text(source.replace(old, new), encoding="utf-8")
    print(f"Updated {path.relative_to(root)} ({count} replacement(s))")


def regex_required(root: Path, path: Path, pattern: str, replacement: str, *, minimum: int = 1) -> None:
    source = path.read_text(encoding="utf-8")
    updated, count = re.subn(pattern, replacement, source)
    if count < minimum:
        raise SystemExit(
            f"Expected at least {minimum} regex replacement(s) for {pattern!r} in {path}, found {count}."
        )
    path.write_text(updated, encoding="utf-8")
    print(f"Updated {path.relative_to(root)} ({count} replacement(s))")


if len(sys.argv) != 2:
    raise SystemExit("Usage: apply_project_unknown_compat.py PROJECT_ROOT")

root = Path(sys.argv[1]).resolve()
if not (root / "settings.gradle").is_file():
    raise SystemExit(f"Project root not found: {root}")

entity = root / "src/main/java/com/unknown/projectunknown/entity/MidnightEntity.java"
commands = root / "src/main/java/com/unknown/projectunknown/command/MidnightCommands.java"
director = root / "src/main/java/com/unknown/projectunknown/world/HorrorDirector.java"
model = root / "src/client/java/com/unknown/projectunknown/client/MidnightGeoModel.java"
renderer = root / "src/client/java/com/unknown/projectunknown/client/MidnightRenderer.java"

# GeckoLib 5.4.6 uses software.bernie.geckolib, not the newer com.geckolib namespace.
for path in (entity, model, renderer):
    source = path.read_text(encoding="utf-8")
    count = source.count("com.geckolib.")
    if count < 1:
        raise SystemExit(f"Expected GeckoLib imports in {path}")
    path.write_text(source.replace("com.geckolib.", "software.bernie.geckolib."), encoding="utf-8")
    print(f"Updated {path.relative_to(root)} ({count} GeckoLib import(s))")

# Minecraft 1.21.11 API changes.
replace_required(root, entity, "this.doHurtTarget(target)", "this.doHurtTarget(serverLevel, target)")
replace_required(
    root, entity,
    'input.getBoolean("forced_hunt_mode").orElse(false)',
    'input.getBooleanOr("forced_hunt_mode", false)',
)

replace_required(
    root, commands,
    "import net.minecraft.server.level.ServerLevel;\n",
    "import net.minecraft.server.level.ServerLevel;\nimport net.minecraft.world.entity.EntitySpawnReason;\n",
)
replace_required(
    root, commands,
    ".requires(source -> source.hasPermission(2))",
    ".requires(Commands.hasPermission(Commands.LEVEL_GAMEMASTERS))",
)
replace_required(
    root, commands,
    "ModEntities.MIDNIGHT_BUTCHER.create(level)",
    "ModEntities.MIDNIGHT_BUTCHER.create(level, EntitySpawnReason.COMMAND)",
)
regex_required(root, commands, r"entity\.moveTo\(([^;]+)\);", r"entity.snapTo(\1);")

# Use stable anchors here: the repo's source ZIP has different nearby whitespace
# from the separately attached copy, despite containing the same API call sites.
if "import net.minecraft.world.entity.EntitySpawnReason;" not in director.read_text(encoding="utf-8"):
    replace_required(
        root, director,
        "import net.minecraft.world.entity.Entity;\n",
        "import net.minecraft.world.entity.Entity;\nimport net.minecraft.world.entity.EntitySpawnReason;\n",
    )
replace_required(
    root, director,
    "ModEntities.MIDNIGHT_BUTCHER.create(level)",
    "ModEntities.MIDNIGHT_BUTCHER.create(level, EntitySpawnReason.NATURAL)",
)
regex_required(root, director, r"entity\.moveTo\(([^;]+)\);", r"entity.snapTo(\1);")

print("Project UNKNOWN compatibility patch applied successfully.")
