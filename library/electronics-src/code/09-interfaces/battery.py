"""Battery life with sleep: the average current for each fraction of time awake, the life of a
CR2032 coin cell, and the point below which the sleep current decides everything."""

capacity, active, sleep = 225.0, 20.0, 0.005  # mAh, and mA awake and asleep
print(" awake        average      life")
for awake in (0.1, 0.01, 0.001, 0.0001, 0.0):
    average = awake * active + (1 - awake) * sleep
    hours = capacity / average
    print(f"{awake * 100:6.2f}%  {average * 1000:9.4f} uA  {hours:7.0f} h, {hours / 24:6.0f} days, "
          f"{(1 - awake) * sleep / average * 100:5.1f}% of it asleep")
print(f"asleep and awake draw the same charge at D = I_sleep / I_active = {sleep / active * 100:.3f}%: below that, "
      f"cut the sleep current")
