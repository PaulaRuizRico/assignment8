import numpy as np
from matplotlib import pyplot as pp
import random

p = 500 #walkers
n = 100
walks = np.zeros((p, n+1))
steps = [0]

for people in range(p):   
        for step in range(1, n+1):
#        walk.append(walk[-1] + random.randint(-1,1))
#        steps.append(step+1)
                walks[people, step] = walks[people, step -1] + random.randint(-1,1)
'''
print(steps)    
print(walk)
'''
steps = np.arange(n+1)
mean_x = np.mean(walks, axis=0)
meanx2= np.mean(walks**2, axis=0)
print(mean_x)
print(meanx2)
'''
pp.plot(steps,walk)
pp.xlabel('Step number')
pp.ylabel('Walk distance (m)')
pp.savefig('randomwalker.png')
'''
pp.plot(steps, meanx2)
pp.xlabel('Step number')
pp.ylabel('Mean displacement squared ($m^2$)')
pp.savefig('random_msd.png')
