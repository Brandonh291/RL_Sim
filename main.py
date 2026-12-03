# This is a project to create a priority of combat for a bot using Q-Learning in Reinforcement Learning system.
import time
from random import randint

import numpy as np
import matplotlib.pyplot as plt


from Character import Character


class LinearQLearningEnvironment:
    def __init__(self, episodes, learn_rate, discount_factor,explore_prob, num_enemies, char = "MAGE"):
        # Sim Specifics
        self.episodes = episodes
        self.learn_rate = learn_rate
        self.discount_factor = discount_factor
        self.explore_prob = explore_prob


        # Create Character
        self.character = Character(char, num_enemies)

        self.n_states = len(self.character.char.state[0])
        self.n_actions = len(self.character.char.mask[0])
        # Create weight table States by Actions
        self.W = np.zeros((self.n_states,self.n_actions))


    def get_state(self):
        # Outputs
        # state = an array of size (# targets, # states) representing the states of each target
        # mask = an array of size (# targets, # actions) representing actions available for each target
        state, mask = self.character.char.get_state()
        return state, mask

    def take_action(self,target, action):
        # Returns the target,action and reward taken by the character based on inputs
        next_state, next_mask, reward, done = self.character.char.take_action(target, action)
        return next_state, next_mask, reward, done

    def get_q(self, state, mask):
        return np.where(mask, state @ self.W, -1e9)

    def update(self, chosen_state, action, reward, next_state, next_mask):
        cur_q = chosen_state @ self.W[:,action]
        target = reward + self.discount_factor * np.max(self.get_q(next_state, next_mask))
        td_error = target - cur_q
        self.W[:, action] += self.learn_rate * td_error * chosen_state

    def choose_action(self, state, mask, exp):
        valid_pairs = np.argwhere(mask)
        if np.random.rand() < exp:
            target, action = valid_pairs[np.random.randint(len(valid_pairs))]
            return int(target), int(action)
        q_grid = self.get_q(state, mask)
        #print("Q grid:\r\n", q_grid)
        target, action = np.unravel_index(int(np.argmax(q_grid)), q_grid.shape)
        return int(target), int(action)


    def display_results(self):
        print("Done")
        #print(self.Q_table)

    def reset(self):
        return self.character.char.reset()


    def run_simulation(self):
        for epoch in range(self.episodes):
            print("Round: " + str(epoch))
            current_state, mask = self.reset()
            exp = 0.7 - (epoch/self.episodes)*0.65

            while True:
                #prev_time = self.character.char_loadout.time
                # Choose

                target,action = self.choose_action(current_state, mask, exp)
                chosen_state = current_state[target].copy()
                #print(f"Current State: {current_state}, Action: {action}")
                # Perform
                next_state, next_mask, reward, done = self.take_action(target, action)

                # Update
                self.update(chosen_state, action, reward, next_state, next_mask)

                # Update state
                current_state, mask = next_state, next_mask
                print(f"Target/Action:\r\n {target} cast {self.character.char.actions[action]["Name"]}")
                print(f"State:\r\n {current_state}\r\n")
                #print(f"W-Post:\r\n {self.W}\r\n")
                #print(f"Reward:\r\n {reward}\r\n")
                time.sleep(1)
                if done:
                    break

        print(f"W-Post: {self.W}   ")

if __name__ == '__main__':
    # Parameters
    epochs = 10000
    lRate = 0.02
    discFact = 0.95
    expProb = 0.1

    sim = LinearQLearningEnvironment(epochs, lRate, discFact, expProb,2, "MAGE")
    sim.run_simulation()

    sim.display_results()


