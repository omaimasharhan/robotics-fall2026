# Mission 3 submission

- Name: (not provided)
- Student ID/email: (not provided)
- Section: (not provided)
- Algorithm: DQN
- Observations: animal_distance, pole_angle, pole_angular_velocity
- Actions: -10, 0, 10
- Reward function: 1 x alive each step + 1 x cart position + 1 x pole angular velocity
- Steps balanced: 118
- Mean cart offset: 47.6% of half-track

## Explanations

### Reward

I chose this reward function to reward the agent for staying balanced and penalize it for hitting the animal.

### Observation

because the agent needs to know its distance from the animal, the poles angle, and how fast the pole is rotating.

### Action

I chose the actions left, right, and zero force so the agent can correct the poles balance or stop pushing when needed.

### Policy_Map

They show which direction the agent prefers to push in different situations and which states it considers better for balancing.