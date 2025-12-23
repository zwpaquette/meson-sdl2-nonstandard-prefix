project('sdl_app', 'c',
  version : '1.0',
  default_options : ['warning_level=3'])

# Find SDL2 dependency
sdl2_dep = dependency('sdl2', version : '>=2.0')

# Source files
sources = ['src/main.c']

# Create executable
executable('sdl_app',
  sources,
  dependencies : sdl2_dep,
  install : false)
