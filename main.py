# This is a project to create a priority of combat for a bot using Q-Learning in Reinforcement Learning system.
import time
from asyncio import wait
from random import randint

import numpy as np
import matplotlib.pyplot as plt


from Character import Character


class SimulationData:
    def __init__(self, episodes, learn_rate, discount_factor,explore_prob, hp = 10000):
        self.hp = hp
        self.episodes = episodes
        self.learn_rate = learn_rate
        self.discount_factor = discount_factor
        self.explore_prob = explore_prob

        self.character = Character("MAGE",hp)
        self.Q_table = np.zeros(self.character.char_loadout.q_array_size)

    def get_state(self):
        return self.character.char_loadout.get_state()

    def take_action(self):
        action = self.character.char_loadout.take_action(self.Q_table, self.explore_prob)
        return action

    def calculate_reward(self):
        return self.character.char_loadout.calculate_reward()

    def update_q_table(self, state, action, next_state, reward):
        pos = state + (action,)
        self.Q_table[pos] += self.learn_rate * (
                reward + self.discount_factor * np.max(self.Q_table[next_state]) - self.Q_table[pos]
        )

    def display_results(self):
        print("Done")
        #print(self.Q_table)

    def reset(self):
        self.character.char_loadout.reset()


    def run_simulation(self):
        for epoch in range(self.episodes):
            self.reset()
            current_state = self.get_state()

            while True:
                prev_time = self.character.char_loadout.time
                # Choose and Perform Action
                action = self.take_action()

                # Get Next State
                next_state = self.get_state()

                # Calculate Reward
                reward = self.calculate_reward()

                # Update Q_Table
                self.update_q_table(current_state, action, next_state, reward)
                print(f"State: {next_state}   "
                      f"Action Taken: {self.character.char_loadout.spell_list[action]["Name"]}"
                      f"   Q_Value: {np.round(self.Q_table[next_state],2)}    "
                      f"Time Passed: {(self.character.char_loadout.time - prev_time):.1f}    "
                      f"Reward: {reward:.2f}")
                #time.sleep(.1)
                #print(Q_table)

                if next_state[0] <= 0:
                    break

                current_state = next_state




if __name__ == '__main__':
    # Parameters
    epochs = 10000
    lRate = 0.8
    discFact = 0.95
    expProb = 0.1

    sim = SimulationData(epochs,lRate, discFact, expProb)
    sim.run_simulation()

    sim.display_results()


