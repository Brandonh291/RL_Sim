# RL_Sim
Combat Sim

Reinforcement Learning Based Combat simulator using World of Warcraft Characters/Talents/Spells/Gear/Etc.

Goal will be to calculate a priority list of actions depending on Single Target (1 Enemy), Cleave (2 Enemies), and AoE (3+ Enemies).

Each is going to run through a Reinforcement Training algorithm to produce a weight list to calculate optimal actions based on states.

Currently using a Linear Approximation style learning and I am planning to then convert the results into some sort of decision priority list to provide standard action guidance depending on the situation.
