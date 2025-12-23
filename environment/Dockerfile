FROM ubuntu:22.04

WORKDIR /app

# Install build dependencies
RUN apt-get update && apt-get install -y \
    build-essential=12.9ubuntu3 \
    meson=0.61.2-1 \
    ninja-build=1.10.1-1 \
    pkg-config=0.29.2-1ubuntu3 \
    wget=1.21.2-2ubuntu1 \
    && rm -rf /var/lib/apt/lists/*

# Download and install SDL2 to /opt/sdl2 (non-standard prefix)
RUN wget -q https://github.com/libsdl-org/SDL/releases/download/release-2.28.5/SDL2-2.28.5.tar.gz && \
    tar xzf SDL2-2.28.5.tar.gz && \
    cd SDL2-2.28.5 && \
    ./configure --prefix=/opt/sdl2 && \
    make -j$(nproc) && \
    make install && \
    cd .. && \
    rm -rf SDL2-2.28.5 SDL2-2.28.5.tar.gz

# Copy the SDL project
COPY app/ /app/

# Set environment
ENV DEBIAN_FRONTEND=noninteractive
