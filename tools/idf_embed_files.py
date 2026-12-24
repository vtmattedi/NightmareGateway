"""Generate the assembly for the dashboard files embedded by src/CMakeLists.txt.

ESP-IDF turns EMBED_FILES into <name>.S files that CMake lists as generated
sources. PlatformIO's ESP-IDF builder only registers the rule that creates them
for some IDF versions, so with IDF 5.5 the build stops on a missing
.pio/build/<env>/index.html.S. Register the rule here for the same files.
"""

import os

Import("env")

# Keep in step with EMBED_FILES in src/CMakeLists.txt.
EMBEDDED_FILES = (
    "src/webServer/WebSite/index.html",
    "src/webServer/WebSite/style.css",
    "src/webServer/WebSite/app.js",
    "src/webServer/WebSite/nightmare_logo.svg",
)

if hasattr(env, "FileToAsm"):
    for relative_path in EMBEDDED_FILES:
        env.FileToAsm(os.path.join(env["PROJECT_DIR"], relative_path), FILE_TYPE="BINARY")
