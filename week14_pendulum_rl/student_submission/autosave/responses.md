# Autosaved RL pendulum responses

- Name: (not provided)
- Student ID/email: (not provided)
- Section: (not provided)

## Reflective check-ins

### action_demo_takeaway

Without a zero action the agent can never stop pushing because 0 force is not included in its available actions.

### algorithm_policy_map_texture

The blockier map is the Q-table because it stores knowledge in separate state bins, while DQN uses a neural network to learn smoother patterns between states.

### algorithm_table_size

**Choice:** It has 8 times as many rows

### background_design_parts

I noticed the agent observes the pole angle, can push the cart left or right, and gets rewarded for keeping the pole balanced and upright.

### ethical_observation_vs_reward

The agent can see the animal, but it will only care if the reward penalizes contact or the episode ends when contact happens

### evaluation_replay_curve_DQN_170

Late in training the agent improved and balanced for longer. In the replay it kept the pole upright for more steps although it still struggled at times.

### evaluation_replay_curve_DQN_300

### evaluation_replay_curve_DQN_370

Late in training the graph showed the agent reaching around 50–80 steps in the replay the agent balanced for 137 steps.

### evaluation_replay_curve_Q-learning_120

### evaluation_replay_curve_Q-learning_140

### evaluation_replay_curve_Q-learning_180

Late in training the agent's score fluctuated with a best score of 114 steps and in the replay the pole stayed upright for a while before falling showing that the agent learned to balance but was not consistent

### evaluation_replay_curve_Q-learning_400

Late in training, the graph showed the agent reaching around 55 steps. In the replay, the agent was able to balance for 141 steps showing improvement compared to earlier runs

### evaluation_replay_curve_Q-learning_500

### evaluation_replay_curve_Q-learning_80

### observation_demo_takeaway

My longest run was without pole angle and balanced for 180 steps. Extra observations can provide useful information, but too many can make learning harder because the agent has more states to explore.

### pendulum_state_variables

Angle tells me how much the pole leans, while angular velocity tells me if and how fast it is rotating

### policy_map_reading_DQN_170

In the region where the pole angle is positive, the agent prefers a positive force meaning it pushes the cart to the right

### policy_map_reading_DQN_300

### policy_map_reading_DQN_370

In the region where the pole angle is negative, the agent prefers a negative force -10 to push the cart left.

### policy_map_reading_Q-learning_120

### policy_map_reading_Q-learning_140

### policy_map_reading_Q-learning_180

In the region where the pole angle is negative and the pole angular velocity is positive the agent prefers a positive force meaning it pushes the cart to the right

### policy_map_reading_Q-learning_400

In the region where the pole angle is positive the agent prefers a positive force (+10) to push the cart to the right.

### policy_map_reading_Q-learning_500

### policy_map_reading_Q-learning_80

### reward_abs_angle

A signed pole angle would reward one side and punish the other, but absolute value punishes drifting either way and pulls the cart back toward the middle.

### reward_demo_objective

The reward made balancing worth keeping the pole upright while spinning was worth increasing the pole's angular velocity

## Mission explanations

### mission_1

**Reward:** I chose it because I wanted the agent to keep the cart centered and the pole upright while reducing its rotation

**Observation:** because the cart position and pole angle help the agent understand its current state and make better decisions to balance the pole

**Action:** because the agent needs to push the cart right or left to correct the poles movement and keep it balanced

**Policy Map:** The preferred push shows which direction the agent learned to move the cart while the state value shows which situations it considers better or worse for balancing the pole

### mission_2

**Reward:** I chose this reward function to keep the agent balanced, keep the cart near the center, and minimize the pole's rotation.

**Observation:** because the agent needs to know the poles position and movement as well as where the cart is on the track

**Action:** because the agent needs to correct the poles balance and sometimes stop pushing

**Policy Map:** They show which direction the agent prefers to push in different situations and which states it considers better for balancing the pole

### mission_3

**Reward:** I chose this reward function to reward the agent for staying balanced and penalize it for hitting the animal.

**Observation:** because the agent needs to know its distance from the animal, the poles angle, and how fast the pole is rotating.

**Action:** I chose the actions left, right, and zero force so the agent can correct the poles balance or stop pushing when needed.

**Policy Map:** They show which direction the agent prefers to push in different situations and which states it considers better for balancing.

## Final reflection

This activity gave me a better understanding of reinforcement learning and how it can be applied to robotics. I learned how an agent uses observations, actions, and rewards to learn how to balance the pole and make decisions. What stood out to me was experimenting with different reward functions and training settings and seeing how small changes affected the agent's performance. I also found it interesting to compare Qlearning and DQN and see how each approach learned different policies. Mission 3 made me think more about the ethical side of robotics because the agent needed to recognize the animal and learn to avoid hitting it. It showed me that simply giving a robot information is not enough and the system also needs to be designed to make responsible decisions. Overall, this activity increased my interest in robotics and computing by allowing me to apply concepts through hands-on experimentation. It also showed me the importance of connecting technical skills with ethical considerations when developing systems that interact with the real world.
