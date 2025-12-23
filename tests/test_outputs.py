"""Tests for Meson SDL2 detection and build task."""
import subprocess
import os
from pathlib import Path


def test_sdl2_installed_in_opt():
    """Verify SDL2 is installed in /opt/sdl2."""
    sdl2_dir = Path("/opt/sdl2")
    assert sdl2_dir.exists(), "/opt/sdl2 directory does not exist"
    
    # Check for library files
    lib_dir = sdl2_dir / "lib"
    assert lib_dir.exists(), "/opt/sdl2/lib directory does not exist"


def test_meson_build_file_exists():
    """Verify meson.build file exists in project."""
    meson_file = Path("/app/sdl_project/meson.build")
    assert meson_file.exists(), "meson.build file does not exist"


def test_builddir_created():
    """Verify Meson build directory was created."""
    builddir = Path("/app/sdl_project/builddir")
    assert builddir.exists(), "builddir was not created"
    assert builddir.is_dir(), "builddir is not a directory"


def test_meson_setup_successful():
    """Verify meson setup completed without errors."""
    builddir = Path("/app/sdl_project/builddir")
    
    # Check for meson-private directory (created by successful setup)
    meson_private = builddir / "meson-private"
    assert meson_private.exists(), "meson-private directory not found - setup may have failed"


def test_build_ninja_file_exists():
    """Verify build.ninja file was generated."""
    build_ninja = Path("/app/sdl_project/builddir/build.ninja")
    assert build_ninja.exists(), "build.ninja not found - meson setup may have failed"


def test_binary_exists():
    """Verify the compiled binary was created."""
    binary = Path("/app/sdl_project/builddir/sdl_app")
    assert binary.exists(), "Compiled binary sdl_app does not exist"


def test_binary_is_executable():
    """Verify the binary has execute permissions."""
    binary = Path("/app/sdl_project/builddir/sdl_app")
    assert os.access(str(binary), os.X_OK), "Binary is not executable"


def test_binary_is_elf():
    """Verify the binary is a valid ELF executable."""
    binary = Path("/app/sdl_project/builddir/sdl_app")
    
    result = subprocess.run(
        ["file", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert "ELF" in result.stdout, "Binary is not an ELF executable"
    assert "executable" in result.stdout.lower(), "File is not marked as executable"


def test_ldd_shows_sdl_linkage():
    """Verify binary links against SDL2 libraries."""
    binary = Path("/app/sdl_project/builddir/sdl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert result.returncode == 0, "ldd command failed"
    assert "libSDL2" in result.stdout, "Binary not linked against libSDL2"


def test_ldd_shows_opt_sdl2_path():
    """Verify binary links against SDL2 in /opt/sdl2 specifically."""
    binary = Path("/app/sdl_project/builddir/sdl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    assert "/opt/sdl2" in result.stdout, (
        "Binary does not link against SDL2 in /opt/sdl2. "
        "It may be linking against system SDL2 instead."
    )


def test_verification_output_exists():
    """Verify verification_output.txt was created."""
    output_file = Path("/app/verification_output.txt")
    assert output_file.exists(), "/app/verification_output.txt does not exist"


def test_verification_output_not_empty():
    """Verify verification output contains content."""
    output_file = Path("/app/verification_output.txt")
    content = output_file.read_text()
    
    assert len(content.strip()) > 0, "verification_output.txt is empty"


def test_verification_output_shows_success():
    """Verify output indicates successful SDL2 initialization."""
    output_file = Path("/app/verification_output.txt")
    content = output_file.read_text()
    
    assert "SDL2" in content or "SDL" in content, "Output does not mention SDL"
    assert "success" in content.lower() or "initialized" in content.lower(), (
        "Output does not indicate successful initialization"
    )


def test_binary_runs_successfully():
    """Verify the binary can be executed without errors."""
    binary = Path("/app/sdl_project/builddir/sdl_app")
    
    env = os.environ.copy()
    env["LD_LIBRARY_PATH"] = "/opt/sdl2/lib"
    env["SDL_VIDEODRIVER"] = "dummy"
    
    result = subprocess.run(
        [str(binary)],
        capture_output=True,
        text=True,
        cwd="/app/sdl_project",
        env=env
    )
    
    assert result.returncode == 0, f"Binary failed with exit code {result.returncode}"


def test_pkg_config_can_find_sdl2():
    """Verify pkg-config can locate SDL2 with correct configuration."""
    env = os.environ.copy()
    env["PKG_CONFIG_PATH"] = "/opt/sdl2/lib/pkgconfig"
    
    result = subprocess.run(
        ["pkg-config", "--exists", "sdl2"],
        capture_output=True,
        env=env
    )
    
    assert result.returncode == 0, "pkg-config cannot find sdl2 even with PKG_CONFIG_PATH set"


def test_pkg_config_returns_correct_libs():
    """Verify pkg-config returns library flags for SDL2."""
    env = os.environ.copy()
    env["PKG_CONFIG_PATH"] = "/opt/sdl2/lib/pkgconfig"
    
    result = subprocess.run(
        ["pkg-config", "--libs", "sdl2"],
        capture_output=True,
        text=True,
        env=env
    )
    
    assert result.returncode == 0, "pkg-config --libs sdl2 failed"
    assert "-L/opt/sdl2/lib" in result.stdout, "pkg-config does not return correct library path"
    assert "-lSDL2" in result.stdout, "pkg-config does not return -lSDL2 flag"


def test_pkg_config_returns_correct_cflags():
    """Verify pkg-config returns compiler flags for SDL2."""
    env = os.environ.copy()
    env["PKG_CONFIG_PATH"] = "/opt/sdl2/lib/pkgconfig"
    
    result = subprocess.run(
        ["pkg-config", "--cflags", "sdl2"],
        capture_output=True,
        text=True,
        env=env
    )
    
    assert result.returncode == 0, "pkg-config --cflags sdl2 failed"
    assert "-I/opt/sdl2/include" in result.stdout or "/opt/sdl2" in result.stdout, (
        "pkg-config does not return correct include path"
    )


def test_meson_log_shows_sdl2_found():
    """Verify Meson's log indicates SDL2 dependency was found."""
    log_file = Path("/app/sdl_project/builddir/meson-logs/meson-log.txt")
    
    if log_file.exists():
        content = log_file.read_text()
        assert "sdl2" in content.lower(), "SDL2 not mentioned in Meson log"
        assert "found" in content.lower() or "yes" in content.lower(), (
            "Meson log does not indicate SDL2 was found"
        )


def test_no_system_sdl2_used():
    """Verify binary does NOT link against system SDL2 paths."""
    binary = Path("/app/sdl_project/builddir/sdl_app")
    
    result = subprocess.run(
        ["ldd", str(binary)],
        capture_output=True,
        text=True
    )
    
    # Should not link against /usr/lib SDL2
    lines_with_sdl = [line for line in result.stdout.split('\n') if 'libSDL2' in line]
    
    for line in lines_with_sdl:
        assert "/usr/lib" not in line, (
            f"Binary incorrectly links against system SDL2: {line}"
        )


def test_source_file_unchanged():
    """Verify source code was not modified (solution should use env vars/config)."""
    source_file = Path("/app/sdl_project/src/main.c")
    content = source_file.read_text()
    
    # Source should still include SDL2 normally
    assert "#include <SDL2/SDL.h>" in content, "Source file was modified"
