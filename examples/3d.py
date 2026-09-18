from fealpy.backend import bm
bm.set_backend('numpy')

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from fealpy.mesh import UniformMesh

domain = [0.0, 1.0, 0.0, 1.0, 0.0, 1.0]
extent = [0, 2, 0, 2, 0, 2]
mesh = UniformMesh(domain, extent)


node = mesh.entity('node') # 获取节点数组
print('node:\n', node)
cell = mesh.entity('cell') # 获取单元数组
print('cell:\n', cell)

fig = plt.figure()
#axes = fig.gca()
axes = fig.add_subplot(111, projection='3d')
mesh.add_plot(axes)
mesh.find_node(axes, showindex=True, fontsize=30) # 显示节点编号
mesh.find_cell(axes, showindex=True, fontsize=40) # 显示单元编号
plt.show()

