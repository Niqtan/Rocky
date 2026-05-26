# General flow of code:
1. If both sides of the camera feed have a wall, then robot goes straight
2. If missing a wall on either side, then robot will turn to (insert direction - depends if you get CW or CCW)

# A comment from the programmer:
- It would be better if this would be something called "P-Control?
which is a mathematical based steering for the robot
This is proven to be much more effective than basic conditonal statements since it
uses real-time data from the HuskyLens to calculate how strongly shoudld it correct its movement.
A proportional output to the input

3. Once the turn is complete and there is now a wall detected on one side, then robot resumes straight path
4. Use the blue/orange lines at the bottom as a way for the machine to count the laps. Keep the code looped until 3 laps are done