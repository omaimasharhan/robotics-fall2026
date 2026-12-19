# Mission 2 submission

- Name: (not provided)
- Student ID/email: (not provided)
- Section: (not provided)
- Algorithm: DQN
- Observations: pole_angle, cart_position, pole_angular_velocity, cart_velocity
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x cart position + 1 x pole angular velocity
- Steps balanced: 126
- Mean cart offset: 7.5% of half-track

## Explanations

### Reward

I chose this reward function to keep the agent balanced, keep the cart near the center, and minimize the pole's rotation.

### Observation

because the agent needs to know the poles position and movement as well as where the cart is on the track

### Action

because the agent needs to correct the poles balance and sometimes stop pushing

### Policy_Map

They show which direction the agent prefers to push in different situations and which states it considers better for balancing the pole