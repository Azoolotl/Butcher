# Building the mod in this repository

## Source bundle

The corrected source bundle is stored at:

`source/project_unknown_0.5.0_source.zip`

Its Gradle configuration follows the standard Fabric Loom repository layout for Minecraft 1.21.11. GitHub Actions validates and builds the source bundle whenever it changes on `main`.

Archive SHA-256:

`da4bb5b29fb9080d07306716ac3fc8ccf09e792a05c22a78ebf54f386d7b6cb4`

## Download the JAR

1. Open the repository's **Actions** tab.
2. Select the latest successful **Build Project UNKNOWN** run.
3. Download the artifact named `butcher-main`.
4. The distributable remapped Fabric JAR is inside the downloaded artifact ZIP.

Use the regular remapped JAR, not a `-dev.jar` or `-sources.jar`.

## Build target

- Minecraft Java 1.21.11
- Java 25 build runtime; Java 21 bytecode target
- Fabric Loader 0.18.1
- Fabric API 0.141.7+1.21.11
- Fabric Loom 1.19.7 (requires Java 25 to run)
- GeckoLib 5.4.6
- Gradle 9.8.2

The workflow runs Gradle/Loom on Java 25 while compiling the mod for Java 21. It extracts the source archive, runs `tools/validate_resources.py`, and then runs `gradle clean build --no-daemon`. The Gradle build includes the JUnit progression tests.

A successful resource check does not replace Minecraft client, world-save, or multiplayer testing. Treat the JAR as a release candidate until it has been tested in-game.
