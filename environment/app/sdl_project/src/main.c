#include <SDL2/SDL.h>
#include <stdio.h>

int main(int argc, char *argv[]) {
    // Initialize SDL
    if (SDL_Init(SDL_INIT_VIDEO) != 0) {
        fprintf(stderr, "SDL_Init Error: %s\n", SDL_GetError());
        return 1;
    }
    
    // Get SDL version
    SDL_version compiled;
    SDL_version linked;
    
    SDL_VERSION(&compiled);
    SDL_GetVersion(&linked);
    
    printf("SDL2 Application Successfully Initialized!\n");
    printf("Compiled against SDL version %d.%d.%d\n",
           compiled.major, compiled.minor, compiled.patch);
    printf("Linked against SDL version %d.%d.%d\n",
           linked.major, linked.minor, linked.patch);
    printf("SDL Video Driver: %s\n", SDL_GetCurrentVideoDriver());
    printf("Test completed successfully!\n");
    
    // Clean up
    SDL_Quit();
    
    return 0;
}
