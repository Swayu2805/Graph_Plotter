import matplotlib.pyplot as plt

x1 = [0, 1, 2, 3, 4]
y1 = [10, 20, 15, 2, 30]
tick_labels = ['A', 'B', 'C', 'D', 'E']

colors = ['hotpink', 'mediumvioletred', 'palevioletred', 'blue', 'deeppink']

plt.bar(x1, y1, tick_label=tick_labels, color=colors, edgecolor='black')

plt.xlabel('X-axis Label')
plt.ylabel('Y-axis Label')

plt.show()
