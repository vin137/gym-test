import gymnasium as gym
import gymnasium_env
env = gym.make("gymnasium_env/GridWorld-v0", render_mode="human")
observation, info = env.reset()

for i in range(1000):
    action = env.action_space.sample() 
    observation, reward, terminated, truncated, info = env.step(action)
    if terminated:
        env.reset()

env.close()