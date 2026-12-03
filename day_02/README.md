# Day 2

## Challenge 1
*Starting at a red waypoint, what distance would the program cause the robot to travel?*

**Thought process:**
1. Read the file containing the list of waypoints. Similar to Day 1, we can use the built-in `open()` function to read the file line by line. In this case all the waypoints are one continuous string of colors (possibly split across lines), so we strip each line with `rstrip()`, concatenate everything into a single string, and then convert it to a list using `list()` so that each color becomes its own instruction.
2. Map each color to its position in the repeating pattern. The pattern is `roygbv`, so we can build a dictionary using `enumerate()` where the keys are the colors and the values are their indices (`r -> 0`, `o -> 1`, ..., `v -> 5`). This lets us compare positions of colors with simple arithmetic instead of walking the pattern manually.
3. Calculate the distance for each move. We keep track of the robot's current color (starting at `r`) and, for every instruction, there are two cases:
   - If the target color comes **after** the current color in the pattern, the distance is just the difference of their indices (`target - current`). For example, `o -> b` is `4 - 1 = 3`.
   - If the target color comes **before or is the same** as the current color, the robot has to wrap around to the next cycle of the pattern. The distance is `6 - (current - target)`. Important thing - when the target is the same color, the difference is `0`, so the distance becomes `6`, which is exactly what we want (the robot never stays in place, it goes to the *next* waypoint of that color).
4. Add the distance to a running `step_count`, update the current color to the target color, and move on to the next instruction. After processing the entire program, `step_count` is the total distance traveled.

## Challenge 2
*Use the Elves' trick to rearrange the instructions in the program. Starting at a red waypoint, what distance would the rearranged program cause the robot to travel?*

**Thought process:**
1. Same setup as Challenge 1 - read the program into a list and build the color-to-index dictionary.
2. The key observation is how the greedy choice behaves. The best possible move from any color is the *same* color (distance 6). The next best is the color just *before* it in the pattern (distance 5), and so on. So starting at `r`:
   - Use up all the `r` instructions first (each one is distance 6).
   - Once `r` runs out, the best option is `v` (distance 5 from `r`). After that, we are at `v`, so the best option is again `v` (distance 6) until those run out.
   - Then `b` (distance 5 from `v`), then all remaining `b`s, and so on.

   This means the greedy order always ends up being: all `r`s, then all `v`s, then `b`s, `g`s, `y`s and finally `o`s - i.e. sorted by how far each color is from `r`, in descending order. This matches the example in the puzzle, where `rybryb` becomes `rrbbyy`.
3. So instead of simulating the greedy choice step by step, we calculate each instruction's distance from `r` (using the same two-case formula from Challenge 1) and store it as a tuple `(color, distance_from_r)`.
4. Sort the list of tuples by the distance using `sorted()` with a lambda function as the key (`lambda x: x[1]`) and `reverse=True`, so the colors furthest from `r` come first. This gives us the rearranged program.
5. Run the rearranged program through exactly the same distance calculation as Challenge 1, starting at `r`, and sum up the distances to get the final result.
