import pygame
import sys
import random
from config import *

# Initialize Pygame
pygame.init()

# Game Constants (now imported from config.py)
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE

# Game Settings
FPS = GAME_SPEED

# Direction constants
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

class Snake:
    def __init__(self):
        """Initialize the snake"""
        # Start snake in the center of the screen
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        
        # Snake body is a list of (x, y) coordinates
        self.body = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]
        self.direction = RIGHT
        self.grow = False
    
    def move(self):
        """Move the snake"""
        # Get the current head position
        head_x, head_y = self.body[0]
        
        # Calculate new head position based on direction
        new_head_x = head_x + self.direction[0]
        new_head_y = head_y + self.direction[1]
        
        # Add new head to the front of the body
        self.body.insert(0, (new_head_x, new_head_y))
        
        # Remove tail unless snake is growing
        if not self.grow:
            self.body.pop()
        else:
            self.grow = False
    
    def change_direction(self, new_direction):
        """Change snake direction (prevent immediate reversal)"""
        # Prevent snake from moving in opposite direction
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction
    
    def get_head(self):
        """Get the head position of the snake"""
        return self.body[0]
    
    def check_collision_with_self(self):
        """Check if snake has collided with itself"""
        head = self.get_head()
        return head in self.body[1:]
    
    def check_collision_with_walls(self):
        """Check if snake has hit the walls"""
        head_x, head_y = self.get_head()
        return (head_x < 0 or head_x >= GRID_WIDTH or 
                head_y < 0 or head_y >= GRID_HEIGHT)
    
    def grow_snake(self):
        """Make the snake grow on next move"""
        self.grow = True
    
    def draw(self, screen):
        """Draw the snake on the screen"""
        for segment in self.body:
            x = segment[0] * GRID_SIZE
            y = segment[1] * GRID_SIZE
            
            # Draw snake segment
            pygame.draw.rect(screen, SNAKE_COLOR, (x, y, GRID_SIZE, GRID_SIZE))
            # Add border for better visibility
            pygame.draw.rect(screen, SNAKE_BORDER_COLOR, (x, y, GRID_SIZE, GRID_SIZE), 2)
    
    def reset(self):
        """Reset snake to initial state"""
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2
        self.body = [(start_x, start_y), (start_x - 1, start_y), (start_x - 2, start_y)]
        self.direction = RIGHT
        self.grow = False

class Food:
    def __init__(self):
        """Initialize food with random position"""
        self.position = self.generate_random_position()
    
    def generate_random_position(self):
        """Generate a random position for food"""
        x = random.randint(0, GRID_WIDTH - 1)
        y = random.randint(0, GRID_HEIGHT - 1)
        return (x, y)
    
    def respawn(self, snake_body=None):
        """Respawn food in a new location, avoiding snake body"""
        while True:
            new_position = self.generate_random_position()
            # Make sure food doesn't spawn on snake body
            if snake_body is None or new_position not in snake_body:
                self.position = new_position
                break
    
    def draw(self, screen):
        """Draw the food on the screen"""
        x = self.position[0] * GRID_SIZE
        y = self.position[1] * GRID_SIZE
        
        # Draw food as a red circle
        center_x = x + GRID_SIZE // 2
        center_y = y + GRID_SIZE // 2
        pygame.draw.circle(screen, FOOD_COLOR, (center_x, center_y), GRID_SIZE // 2 - 2)

class SnakeGame:
    def __init__(self):
        """Initialize the Snake Game"""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.large_font = pygame.font.Font(None, 72)
        
        # Game state variables
        self.running = True
        self.game_over = False
        self.score = 0
        
        # Initialize game objects
        self.snake = Snake()
        self.food = Food()
        self.food.respawn(self.snake.body)
        
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.restart_game()
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
                else:
                    # Snake movement controls
                    if event.key == pygame.K_UP or event.key == pygame.K_w:
                        self.snake.change_direction(UP)
                    elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                        self.snake.change_direction(DOWN)
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                        self.snake.change_direction(LEFT)
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                        self.snake.change_direction(RIGHT)
    
    def update(self):
        """Update game logic"""
        if not self.game_over:
            # Move the snake
            self.snake.move()
            
            # Check for collisions
            if self.snake.check_collision_with_walls() or self.snake.check_collision_with_self():
                self.game_over = True
                return
            
            # Check if snake ate food
            if self.snake.get_head() == self.food.position:
                self.score += SCORE_PER_FOOD
                self.snake.grow_snake()
                self.food.respawn(self.snake.body)
    
    def draw(self):
        """Draw everything on the screen"""
        self.screen.fill(BACKGROUND_COLOR)
        
        if self.game_over:
            self.draw_game_over()
        else:
            # Draw game objects
            self.snake.draw(self.screen)
            self.food.draw(self.screen)
            self.draw_score()
        
        pygame.display.flip()
    
    def draw_score(self):
        """Draw the current score"""
        score_text = self.font.render(f"Score: {self.score}", True, TEXT_COLOR)
        self.screen.blit(score_text, (10, 10))
    
    def draw_game_over(self):
        """Draw game over screen"""
        # Game over text
        game_over_text = self.large_font.render("GAME OVER", True, GAME_OVER_COLOR)
        game_over_rect = game_over_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 - 50))
        self.screen.blit(game_over_text, game_over_rect)
        
        # Final score
        final_score_text = self.font.render(f"Final Score: {self.score}", True, TEXT_COLOR)
        final_score_rect = final_score_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2))
        self.screen.blit(final_score_text, final_score_rect)
        
        # Restart instructions
        restart_text = self.font.render("Press SPACE to restart or ESC to quit", True, TEXT_COLOR)
        restart_rect = restart_text.get_rect(center=(WINDOW_WIDTH//2, WINDOW_HEIGHT//2 + 50))
        self.screen.blit(restart_text, restart_rect)
    
    def restart_game(self):
        """Restart the game"""
        self.game_over = False
        self.score = 0
        self.snake.reset()
        self.food.respawn(self.snake.body)
    
    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()

def main():
    """Main function to start the game"""
    game = SnakeGame()
    game.run()

if __name__ == "__main__":
    main()