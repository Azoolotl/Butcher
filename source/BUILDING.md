# Project UNKNOWN 0.5.0 build

The GitHub Actions workflow extracts the source archive, applies the Minecraft 1.21.11 / GeckoLib 5.4.6 compatibility patcher, validates resources, and runs:

```bash
gradle clean remapJar --no-daemon
```

This produces the remapped Fabric mod JAR in the project's `build/libs/` directory. The workflow uploads the distributable JAR as the `project-unknown-0.5.0` artifact.

The packaging job intentionally targets `remapJar` rather than Gradle's aggregate `build` task. The latter also compiles test-only JUnit dependencies; Maven Central rate-limited the CI runner while resolving JUnit 5.11.4, despite main and client compilation and remapping having succeeded.
