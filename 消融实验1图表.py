import matplotlib.pyplot as plt
import numpy as np

metrics = ['MAE', 'RMSE']
full = [1.48, 1.77]
wov = [2.23, 2.43]

x = np.arange(len(metrics))
width = 0.35

plt.bar(x - width/2, full, width, label='Full Model')
plt.bar(x + width/2, wov, width, label='w/o Vision')

plt.xticks(x, metrics)
plt.ylabel('Error')
plt.legend()
plt.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('ablation_vision_bar.pdf')
