# Mission 1 submission

- Name: (not provided)
- Student ID/email: (not provided)
- Section: (not provided)
- Algorithm: Q-learning
- Observations: cart_position, cart_velocity, pole_angular_velocity, pole_angle
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x cart position + 1 x pole angle
- Steps balanced: 114
- Mean cart offset: 12.6% of half-track

## Explanations

### Reward

I chose it because I wanted the agent to keep the cart centered and the pole upright while reducing its rotation

### Observation

because the cart position and pole angle help the agent understand its current state and make better decisions to balance the pole

### Action

because the agent needs to push the cart right or left to correct the poles movement and keep it balanced

### Policy_Map

The preferred push shows which direction the agent learned to move the cart while the state value shows which situations it considers better or worse for balancing the pole