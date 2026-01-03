# Ten pin Bowling score calculator

## Problem Statement

This project calculates the total score of a single ten-pin bowling game using standard bowling rules.
The input is provided as a string representing bowling rolls .

## Input Format

The input is a string that represents bowling rolls:

- X : Strike
- / : Spare
- - : Miss
- 0–9 : Number of pins knocked down

## Approach

1. The input is taken as a string and converted into a list of numeric roll values for easier frame-by-frame scoring.
2. The game is scored frame by frame (10 frames total).
3. For strikes and spares, the score includes bonus points from the rolls that follow.
4. The final score is the sum of all frame scores.

## Project Structure

- bowling.py : Contains the bowling score calculation logic.
- test_bowling.py : Contains test cases to validate the solution.
