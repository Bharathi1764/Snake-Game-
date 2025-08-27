# Snake Game

A classic snake game built with Python and Pygame.

## How to Play

1.  **Installation:**
    *   Make sure you have Python installed.
    *   Install the necessary dependencies by running the following command:
        ```
        pip install -r requirements.txt
        ```

2.  **Running the Game:**
    *   Run the game using the following command:
        ```
        python snake_game.py
        ```

## Controls

*   **Arrow Keys:** Control the direction of the snake (Up, Down, Left, Right).
*   **Speed Buttons:**
    *   `+` button: Increase the snake's speed.
    *   `-` button: Decrease the snake's speed.
*   **Settings Button:** (Placeholder)

## Gameplay

*   The goal is to eat the food (red circles) to grow your snake.
*   The game ends if the snake collides with its own body.
*   The game wraps around the screen, so if you go off one side, you'll appear on the other.
*   Your high score is saved and displayed on the screen.

## DSA Features

This project utilizes several data structures and algorithms to create the game logic:

*   **`collections.deque`:** The snake's body is implemented using a `deque` (double-ended queue). This data structure is highly efficient for adding and removing elements from both ends, which is perfect for the snake's movement. When the snake moves, a new head is added to the front, and the tail is removed from the back, both of which are O(1) operations with a `deque`.

*   **Tuples:** The coordinates of the snake's segments and the food are stored as tuples `(x, y)`. Tuples are immutable and efficient for storing fixed data like coordinates.

*   **Collision Detection:** The game uses simple but effective collision detection algorithms to check for:
    *   **Food Collision:** Comparing the coordinates of the snake's head with the food's coordinates.
    *   **Self Collision:** Checking if the coordinates of the snake's head are present in the rest of its body.