# Building the mod in this repository

## Upload the source bundle

1. Download `project_unknown_0.5.0_source.zip` from the project handoff.
2. In this repository, create the `source/` directory if it does not exist.
3. Upload the ZIP at this exact path:

   `source/project_unknown_0.5.0_source.zip`

4. Commit the upload to `main`. The **Build Project UNKNOWN** workflow runs automatically.

Expected archive SHA-256:

`2567932e43e2be83c2387cc517a80c7f1c40c220ae6250a948eaeb5fe0a786c5`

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
