# Mage Class
import time

import numpy as np
from Spell_List import Mage_Spell


class Mage:
    # ==========================================
    # INITIALIZATION
    # ==========================================
    def __init__(self,num_enemies):
        self.max_enemies = num_enemies
        self.reset()

    def get_state(self):
        self.state = []
        self.mask = []

        # Create self state and mask
        self.state.append([
            1.0,
            self.cur_health/self.max_health, # Self Hp
            self.cur_mana/self.max_mana,    # Self mana
            self.cur_health/self.max_health # Self Hp

        ])
        self.mask.append([
            False, # Can not perform actions on self
            False,
            False
        ])

       # Create enemy state and mask
        for i in range(self.max_enemies):
            self.state.append([
                1.0,
                self.cur_health/self.max_health, # Need to know char hp
                self.cur_mana/self.max_mana,  # need to know char mana
                self.enemies[i]["HP"]/self.enemies[i]["Max_HP"]
            ])
            self.mask.append([
                self.cur_mana>10,
                self.cur_mana>300,
                self.cur_mana>500
            ])

        return (np.array(self.state),
                np.array(self.mask),
                )

    def take_action(self, target, action):
        #######################
        # Perform Action
        #######################
        pre_dam = self.damage
        pre_time = self.time
        if target >= 1:
            if self.enemies[target-1]["HP"] > 0:
                self.enemies[target-1]["HP"] -= 100 + action*100
                self.damage += 100 + action*100
                self.cur_mana -= 100 + action*100
        self.time += (action+1) * 1

        self.reward, self.done = self.calculate_reward(pre_dam, pre_time)

        self.next_state, self.next_mask = self.get_state()

        return self.next_state, self.next_mask, self.reward, self.done


    def calculate_reward(self,pre_dam, pre_time):
        reward = (self.damage-pre_dam) / (self.time-pre_time)
        done = False
        for i in range(self.max_enemies):
            if self.enemies[i]["HP"] <= 0:
                self.enemies[i]["HP"] = 0
                reward += 1
                self.killed += 1
        if self.killed == self.max_enemies:
            done = True
        return reward, done

    def reset(self):
        self.cur_health, self.max_health = 10000, 10000
        self.cur_mana, self.max_mana = 10000, 10000
        self.time = 0.0
        self.dps = 0.0
        self.damage = 0.0
        self.killed = 0
        # Create enemies
        self.enemies = []
        for i in range(self.max_enemies):
            hp = 10000
            self.enemies.append({
                "HP":hp,
                "Max_HP":hp,
                "Dead":False
            })
        return self.get_state()
