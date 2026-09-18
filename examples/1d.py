from fealpy.backend import bm
bm.set_backend('numpy')

import matplotlib.pyplot as plt
from fealpy.mesh import UniformMesh

domain = [0.0, 1.0]
#extent = [0, 10]
#mesh = UniformMesh(domain, extent)

# 另一种接口模式
extent = [0, 10]
h = (domain[1] - domain[0]) / (extent[1] - extent[0])
origin = domain[0]
mesh = UniformMesh(extent, h, origin)

node = mesh.entity('node') # 获取节点数组
print('node:\n', node)
cell = mesh.entity('cell') # 获取单元数组
print('cell:\n', cell)

fig = plt.figure()
axes = fig.gca()
mesh.add_plot(axes)
mesh.find_node(axes, showindex=True, fontsize=30) # 显示节点编号
mesh.find_cell(axes, showindex=True, fontsize=40) # 显示单元编号
plt.show()

