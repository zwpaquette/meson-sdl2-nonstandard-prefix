#!/bin/bash
# CANARY_STRING_PLACEHOLDER

set -e  # Exit immediately if any command fails

echo "=========================================="
echo "Fixing Meson SDL2 Detection"
echo "=========================================="

# Step 1: Navigate to project directory
cd /app/sdl_project

# Step 2: Identify the problem
echo "Step 1: Diagnosing the issue..."
echo "SDL2 is installed at: /opt/sdl2"
echo "Default pkg-config cannot find it because it's not in standard paths"

# Step 3: Set PKG_CONFIG_PATH to include SDL2's pkg-config directory
echo "Step 2: Configuring PKG_CONFIG_PATH..."
export PKG_CONFIG_PATH="/opt/sdl2/lib/pkgconfig:${PKG_CONFIG_PATH}"
echo "PKG_CONFIG_PATH=${PKG_CONFIG_PATH}"

# Verify pkg-config can now find SDL2
if pkg-config --exists sdl2; then
    echo "✓ pkg-config can now find sdl2"
    pkg-config --modversion sdl2
else
    echo "✗ pkg-config still cannot find sdl2"
    exit 1
fi

# Step 4: Set LD_LIBRARY_PATH for runtime linking
echo "Step 3: Configuring LD_LIBRARY_PATH..."
export LD_LIBRARY_PATH="/opt/sdl2/lib:${LD_LIBRARY_PATH}"
echo "LD_LIBRARY_PATH=${LD_LIBRARY_PATH}"

# Step 5: Run meson setup
echo "Step 4: Running meson setup..."
rm -rf builddir
meson setup builddir

# Verify meson found SDL2
if [ $? -eq 0 ]; then
    echo "✓ Meson setup completed successfully"
else
    echo "✗ Meson setup failed"
    exit 1
fi

# Step 6: Build the project
echo "Step 5: Building the project..."
meson compile -C builddir

# Step 7: Verify binary was created
echo "Step 6: Verifying binary..."
if [ -f builddir/sdl_app ]; then
    echo "✓ Binary created: builddir/sdl_app"
else
    echo "✗ Binary not found"
    exit 1
fi

# Step 8: Check ldd output
echo "Step 7: Checking library linkage with ldd..."
ldd builddir/sdl_app | tee /tmp/ldd_output.txt

# Verify it links against /opt/sdl2
if grep -q "/opt/sdl2" /tmp/ldd_output.txt; then
    echo "✓ Binary links against SDL2 in /opt/sdl2"
else
    echo "✗ Binary does not link against /opt/sdl2"
    echo "ldd output:"
    cat /tmp/ldd_output.txt
    exit 1
fi

# Step 9: Run the application
echo "Step 8: Running the application..."
cd /app/sdl_project

# Set SDL to use dummy video driver (no display needed)
export SDL_VIDEODRIVER=dummy

# Run and capture output
./builddir/sdl_app | tee /app/verification_output.txt

# Step 10: Verify output
if [ -f /app/verification_output.txt ]; then
    echo "✓ Created /app/verification_output.txt"
    echo "Contents:"
    cat /app/verification_output.txt
else
    echo "✗ Failed to create verification output"
    exit 1
fi

echo "=========================================="
echo "✓ Task completed successfully!"
echo "✓ SDL2 detected from /opt/sdl2"
echo "✓ Project built successfully"
echo "✓ Binary links correctly"
echo "✓ Application runs successfully"
echo "=========================================="
