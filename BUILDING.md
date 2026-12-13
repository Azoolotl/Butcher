# Building the mod in this repository

1. Upload `project_unknown_0.5.0_source.zip` into a new `source/` folder at the repository root.
2. Commit the file to `main`.
3. Wait for the **Build Project UNKNOWN** GitHub Actions workflow to finish.
4. Download the `butcher-main` artifact from the successful run.

The workflow unpacks the source archive into a temporary directory, validates resources, runs the Gradle build with Java 21 / Gradle 9.2.1, and uploads only the distributable remapped JAR.

If the workflow fails, open the run and inspect the failed step. Compilation failures must be fixed in the source project before treating the JAR as usable.
