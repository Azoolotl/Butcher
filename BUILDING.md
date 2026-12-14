# Building the mod in this repository

## Source bundle

The source bundle is stored at:

`source/project_unknown_0.5.0_source.zip`

The Gradle settings in the archive use the standard Fabric Loom repository layout for Minecraft 1.21.11. The source bundle is validated and built automatically whenever it changes on `main`.

Archive SHA-256:

`27eef8bab6b9b16c08a0990b1f031eac41ad0b9305bf34ca2eedf69f9e555f94`

## Download the JAR

1. Open the repository's **Actions** tab.
2. Select the latest successful **Build Project UNKNOWN** run.
3. Download the artifact named `butcher-main`.
4. The distributable remapped Fabric JAR is inside the downloaded artifact ZIP.

Use the regular remapped JAR, not a `-dev.jar` or `-sources.jar`.

## Build target

- Minecraft Java 1.21.11
- Java 21
- Fabric Loader 0.18.1
- Fabric API 0.141.7+1.21.11
- Fabric Loom 1.14.10
- GeckoLib 5.4.6
- Gradle 9.2.1

The workflow extracts the source archive, runs `tools/validate_resources.py`, and then runs `gradle clean build --no-daemon`. The Gradle build includes the JUnit progression tests.

A successful resource check does not replace Minecraft client, world-save, or multiplayer testing. Treat the JAR as a release candidate until it has been tested in-game.
