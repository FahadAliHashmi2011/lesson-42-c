import matplotlib.pyplot as plt
xAxis =[i + 0.5 for i, _ in enumerate(xAxis)]
plt.bar(xAxis, yAxis)
plt.title("title name")
plt.xlabel("xAxis name")
plt.ylabel("yAxis name")
plt.show()
plt.xticks([i + 0.5 for i, _ in enumerate(xAxis)], xAxis)
plt.show()
