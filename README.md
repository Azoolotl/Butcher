# The Midnight Butcher — Project UNKNOWN

Minecraft Java 1.21.11 · Fabric · Java 21 · Source milestone 0.5.0

This repository is configured to build the Project UNKNOWN Fabric mod into a remapped Minecraft JAR using GitHub Actions.

## Add the source bundle

The repository was empty when the build scaffold was installed. Add the source archive from the Project UNKNOWN 0.5.0 package at this exact path:

`source/project_unknown_0.5.0_source.zip`

The archive contains the Gradle project under its top-level `project_unknown/` folder. Do not extract it manually; the workflow does that automatically.

After uploading the ZIP and committing it to `main`, the **Build Project UNKNOWN** workflow runs. You can also start it from the Actions tab using **Run workflow**.

## Download the JAR

1. Open the repository's **Actions** tab.
2. Select the latest successful **Build Project UNKNOWN** run.
3. Download the artifact named `butcher-<branch-or-tag>`.
4. The distributable mod JAR is inside the artifact ZIP.

Use the regular remapped JAR, not a `-dev.jar` or `-sources.jar`.

## Build target

- Minecraft Java 1.21.11
- Fabric Loader 0.18.1
- Fabric API 0.141.1+1.21.11
- Java 21
- Fabric Loom 1.14.10
- GeckoLib 5.4.6
- Gradle 9.2.1

The workflow validates the resources, then runs `gradle clean build --no-daemon`.

## Important

A workflow scaffold is not a compiled mod. The JAR only exists after the source archive is uploaded and a GitHub Actions run completes successfully. A successful resource validation does not replace Minecraft client and multiplayer testing.
