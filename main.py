# This is a project to create a priority of combat for a bot using Q-Learning in Reinforcement Learning system.
import time
from asyncio import wait
from random import randint

import numpy as np
import matplotlib.pyplot as plt


from Character import Character

features = [
    "0: "
]

class LinearQLearning:
    def __init__(self, episodes, learn_rate, discount_factor,explore_prob, hp = 10000):
        # Sim Specifics
        self.hp = hp
        self.episodes = episodes
        self.learn_rate = learn_rate
        self.discount_factor = discount_factor
        self.explore_prob = explore_prob


        # Create Character
        self.character = Character("MAGE",hp)
        self.n_actions = self.character.char_loadout.n_actions
        self.n_states = len(self.character.char_loadout.state)

        # Create weight table States by Actions
        self.W = np.zeros((self.n_states,self.n_actions))
    def get_state(self):
        # Returns a state as a single 1D array
        return self.character.char_loadout.get_state()

    def take_action(self,current_state):
        action = self.character.char_loadout.take_action(current_state, self.explore_prob, self.W)
        return action

    def calculate_reward(self):
        return self.character.char_loadout.calculate_reward()

    def update_q_table(self, state, action, next_state, reward):
        cur_q = (state @ self.W)[action]

        next_q = (next_state @ self.W)
        max_next_q = np.max(next_q)

        target = reward + self.discount_factor * max_next_q
        td_error = target - cur_q

        self.W[:, action] += self.learn_rate * td_error * state



    def display_results(self):
        print("Done")
        #print(self.Q_table)

    def reset(self):
        self.character.char_loadout.reset()


    def run_simulation(self):
        for epoch in range(self.episodes):
            print("Round: " + str(epoch))
            self.reset()
            current_state = self.get_state()

            while True:
                #prev_time = self.character.char_loadout.time
                # Choose and Perform Action
                action = self.take_action(current_state)

                # Get Next State
                next_state = self.get_state()

                # Calculate Reward
                reward = self.calculate_reward()

                # Update Q_Table
                self.update_q_table(current_state, action, next_state, reward)
                print(f"State: {current_state}   Action: {action}   Reward: {reward}")
                #time.sleep(0.1)

                if next_state[1] <= 0:
                    break

                current_state = next_state

        print(f"W-Post: {self.W}   ")

if __name__ == '__main__':
    # Parameters
    epochs = 10000
    lRate = 0.8
    discFact = 0.95
    expProb = 0.1

    sim = LinearQLearning(epochs, lRate, discFact, expProb)
    sim.run_simulation()

    sim.display_results()


