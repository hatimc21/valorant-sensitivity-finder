import pygame
import random
import time
import math
from pygame.math import Vector2

# --- Test Configuration ---
TEST_DURATION_SECONDS = 60
TARGET_RADIUS = 25
BACKGROUND_COLOR = (20, 20, 30)
TARGET_COLOR = (255, 99, 71)
CROSSHAIR_COLOR = (255, 255, 255)
TEXT_COLOR = (200, 200, 200)

# --- TTL Configuration ---
# We are now using a fixed TTL for a consistent challenge.
TARGET_TTL_SECONDS = 1.5

class Target:
    """Represents a target with a fixed time-to-live."""
    def __init__(self, x, y, radius):
        self.pos = Vector2(x, y)
        self.radius = radius
        self.spawn_time = time.time()

    def draw(self, screen):
        pygame.draw.circle(screen, TARGET_COLOR, (int(self.pos.x), int(self.pos.y)), self.radius)

    def is_clicked(self, click_pos):
        return self.pos.distance_to(click_pos) <= self.radius

    def has_expired(self):
        return (time.time() - self.spawn_time) > TARGET_TTL_SECONDS

def run_tests(monitor, baseline_sens):
    """
    Runs the final graphical test with a fixed target TTL.
    """
    pygame.init()

    screen = pygame.display.set_mode((monitor.width, monitor.height), pygame.FULLSCREEN)
    pygame.display.set_caption("Performance Test")
    pygame.mouse.set_visible(False)
    pygame.event.set_grab(True)
    
    font = pygame.font.SysFont("Arial", 24)

    # --- Test Variables ---
    hits = 0
    misses_click = 0 # Missed by clicking wrong spot
    misses_timeout = 0 # Missed by being too slow
    overshoots = 0
    undershoots = 0
    reaction_times = []
    
    crosshair_pos = Vector2(monitor.width / 2, monitor.height / 2)
    padding = 100
    
    def spawn_new_target():
        """Creates a new target at a random position."""
        x = random.randint(padding, monitor.width - padding)
        y = random.randint(padding, monitor.height - padding)
        return Target(x, y, TARGET_RADIUS)

    target = spawn_new_target()
    # Log the starting position of the flick when the target appears
    flick_start_pos = crosshair_pos.copy()

    start_time = time.time()
    running = True

    while running:
        current_time = time.time()
        if current_time - start_time >= TEST_DURATION_SECONDS:
            running = False

        # --- Check for Target Timeout ---
        if target.has_expired():
            misses_timeout += 1
            target = spawn_new_target()
            flick_start_pos = crosshair_pos.copy() # Update start pos for the next flick

        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False
            
            if event.type == pygame.MOUSEMOTION:
                raw_movement = Vector2(event.rel)
                crosshair_pos += raw_movement * baseline_sens
                crosshair_pos.x = max(0, min(monitor.width, crosshair_pos.x))
                crosshair_pos.y = max(0, min(monitor.height, crosshair_pos.y))

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Log reaction time for this successful click
                reaction_times.append((current_time - target.spawn_time) * 1000)
                
                # Calculate overshoot/undershoot based on the flick's start position
                vec_flick_ideal = target.pos - flick_start_pos
                if vec_flick_ideal.length() > 0:
                    vec_flick_actual = crosshair_pos - flick_start_pos
                    projection = vec_flick_actual.dot(vec_flick_ideal.normalize())
                    if projection > vec_flick_ideal.length():
                        overshoots += 1
                    else:
                        undershoots += 1

                # Check for hit or miss
                if target.is_clicked(crosshair_pos):
                    hits += 1
                else:
                    misses_click += 1
                
                # Spawn the next target
                target = spawn_new_target()
                flick_start_pos = crosshair_pos.copy() # Update start pos for the next flick

        # --- Drawing and HUD ---
        screen.fill(BACKGROUND_COLOR)
        target.draw(screen)

        # Calculate live stats
        time_left = max(0, TEST_DURATION_SECONDS - (current_time - start_time))
        total_targets_spawned = hits + misses_click + misses_timeout
        accuracy = (hits / total_targets_spawned) if total_targets_spawned > 0 else 0
        
        # Render HUD text
        screen.blit(font.render(f"Time: {time_left:.1f}s", True, TEXT_COLOR), (20, 20))
        screen.blit(font.render(f"Accuracy: {accuracy:.1%}", True, TEXT_COLOR), (20, 50))
        screen.blit(font.render(f"Hits: {hits}", True, TEXT_COLOR), (20, 80))
        screen.blit(font.render(f"Timed Out: {misses_timeout}", True, TEXT_COLOR), (20, 110))

        # Render Crosshair
        pygame.draw.line(screen, CROSSHAIR_COLOR, (crosshair_pos.x - 10, crosshair_pos.y), (crosshair_pos.x + 10, crosshair_pos.y), 2)
        pygame.draw.line(screen, CROSSHAIR_COLOR, (crosshair_pos.x, crosshair_pos.y - 10), (crosshair_pos.x, crosshair_pos.y + 10), 2)
        
        pygame.display.flip()

    pygame.quit()

    # --- Final Results Calculation ---
    total_clicks = hits + misses_click
    total_targets_spawned = hits + misses_click + misses_timeout
    final_accuracy = (hits / total_targets_spawned) if total_targets_spawned > 0 else 0
    overshoot_percentage = (overshoots / total_clicks) if total_clicks > 0 else 0.5
    avg_reaction_time = sum(reaction_times) / len(reaction_times) if reaction_times else 0

    return {
        "accuracy": final_accuracy,
        "overshoot_percentage": overshoot_percentage,
        "average_reaction_time": avg_reaction_time,
        "targets_timed_out": misses_timeout
    }