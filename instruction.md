# Fix Meson Build Detection of SDL2 in Non-Standard Prefix

Your task is to diagnose and fix a Meson-based C project that fails to detect SDL2 because the library is installed in a non-standard prefix (`/opt/sdl2`). Configure the environment and build system so the project successfully configures, builds, and links against the correct SDL2 installation.

## Problem Description

A C project at `/app/sdl_project` uses the Meson build system and depends on SDL2. The project's `meson.build` file attempts to find SDL2 using `dependency('sdl2')`, but SDL2 is installed in `/opt/sdl2` instead of the standard system paths (`/usr` or `/usr/local`). Currently, `meson setup builddir` fails because it cannot locate the SDL2 library.

## Requirements

Your solution must:

1. **Configure PKG_CONFIG_PATH** environment variable to include the pkg-config directory under `/opt/sdl2` so that SDL2 can be discovered
2. **Configure LD_LIBRARY_PATH** environment variable to include the library directory under `/opt/sdl2` so the runtime linker can find SDL2 shared libraries
3. **Run meson setup** successfully in `/app/sdl_project/builddir` to configure the build
4. **Build the project** using `meson compile -C builddir` without errors
5. **Verify the binary** at `/app/sdl_project/builddir/sdl_app` was created and is executable
6. **Verify runtime linking** by running `ldd` on the binary and confirming it links against SDL2 libraries in `/opt/sdl2`
7. **Run the application** successfully and write its output to `/app/verification_output.txt`

## Constraints

- SDL2 is installed at `/opt/sdl2` and cannot be moved or reinstalled
- Must use Meson build system (already configured in the project)
- Must configure environment variables persistently for build and runtime
- The solution must work without modifying the project's `meson.build` file
- May optionally use a Meson cross file or native file if environment variables alone are insufficient
- The compiled binary must successfully find SDL2 libraries at runtime

## Files

- Input: `/app/sdl_project/meson.build` (Meson build configuration)
- Input: `/app/sdl_project/src/main.c` (C source code using SDL2)
- Input: `/opt/sdl2/` (SDL2 installation directory)
- Output: `/app/sdl_project/builddir/` (Meson build directory)
- Output: `/app/sdl_project/builddir/sdl_app` (compiled binary)
- Output: `/app/verification_output.txt` (output from running the binary)

## Success Criteria

1. `meson setup builddir` completes successfully without SDL2 detection errors
2. `meson compile -C builddir` builds the project without errors
3. Binary `/app/sdl_project/builddir/sdl_app` exists and is executable
4. `ldd` output shows the binary links against SDL2 libraries in `/opt/sdl2`
5. Running the binary succeeds and produces expected output
6. `/app/verification_output.txt` contains the application output
