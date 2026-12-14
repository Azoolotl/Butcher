# Building the mod in this repository

## Source bundle

The corrected source bundle is stored at:

`source/project_unknown_0.5.0_source.zip`

Its Gradle configuration follows the standard Fabric Loom repository layout for Minecraft 1.21.11. GitHub Actions validates and builds the source bundle whenever it changes on `main`.

Archive SHA-256:

`6a0f9e7ea02ca7bc5fbdc448b4bbc719e06aa27cadbda17821ed2106bb88ba73`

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
