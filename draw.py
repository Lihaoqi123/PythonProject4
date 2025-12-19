import matplotlib.pyplot as plt
import math

# ===================== 1. 定义数据（与报告中测试场景一致） =====================
# 节点坐标（A-G）
nodes = {
    'A': (0, 0),
    'B': (10, 0),
    'C': (20, 0),
    'D': (10, 10),
    'E': (20, 10),
    'F': (30, 10),
    'G': (10, 20)
}

# UE分配后的路段流量（正向路段，与报告结果一致）
link_flows = {
    'A→B': 2430.56,
    'B→C': 1944.44,
    'B→D': 486.11,
    'B→E': 0.00,
    'C→E': 1944.44,
    'E→F': 2430.56,
    'D→G': 1458.33,
    'D→E': 486.11
}

# 路段起讫点映射（用于绘制线段）
link_nodes = {
    'A→B': ('A', 'B'),
    'B→C': ('B', 'C'),
    'B→D': ('B', 'D'),
    'B→E': ('B', 'E'),
    'C→E': ('C', 'E'),
    'E→F': ('E', 'F'),
    'D→G': ('D', 'G'),
    'D→E': ('D', 'E')
}


# ===================== 2. 可视化核心代码 =====================
def plot_transportation_network():
    # 设置画布和中文支持
    plt.figure(figsize=(14, 10))
    plt.rcParams['font.sans-serif'] = ['SimHei']  # 支持中文
    plt.rcParams['axes.unicode_minus'] = False  # 支持负号

    # 绘制节点（红色散点+标注）
    node_x = [nodes[node][0] for node in nodes]
    node_y = [nodes[node][1] for node in nodes]
    plt.scatter(node_x, node_y, c='#d62728', s=300, zorder=5, edgecolors='black', linewidth=2)

    # 标注节点名称
    for node, (x, y) in nodes.items():
        plt.text(x + 0.8, y + 0.8, node, fontsize=14, fontweight='bold', zorder=6)

    # 绘制路段和流量标注
    displayed_links = set()  # 避免双向路段重复绘制
    for link_name, flow in link_flows.items():
        from_node, to_node = link_nodes[link_name]
        link_key = ''.join(sorted([from_node, to_node]))

        if link_key not in displayed_links:
            # 获取路段坐标
            x1, y1 = nodes[from_node]
            x2, y2 = nodes[to_node]

            # 绘制路段（根据流量调整线宽，流量越大线越粗）
            line_width = 2 + (flow / max(link_flows.values())) * 3  # 线宽范围2-5
            plt.plot([x1, x2], [y1, y2], 'black', linewidth=line_width, zorder=2, alpha=0.8)

            # 计算路段中点（用于标注流量）
            mid_x = (x1 + x2) / 2
            mid_y = (y1 + y2) / 2

            # 标注流量（黄色背景框）
            flow_text = f"{link_name}\n流量：{flow:.1f} veh/h"
            plt.text(mid_x, mid_y + 0.5, flow_text,
                     fontsize=10, ha='center', va='bottom',
                     bbox=dict(boxstyle='round,pad=0.5', facecolor='#ffd700', alpha=0.8, edgecolor='black'),
                     zorder=4)

            displayed_links.add(link_key)

    # 设置图表样式
    plt.xlabel('X坐标（km）', fontsize=14, fontweight='bold')
    plt.ylabel('Y坐标（km）', fontsize=14, fontweight='bold')
    plt.title('交通分配路网拓扑及UE分配流量分布', fontsize=16, fontweight='bold', pad=20)
    plt.grid(True, alpha=0.3, linestyle='--', zorder=1)
    plt.axis('equal')  # 保证坐标比例一致

    # 调整坐标轴范围，避免标签超出
    plt.xlim(-2, 32)
    plt.ylim(-2, 22)

    # 保存高清图片
    plt.tight_layout()
    plt.savefig('交通分配可视化结果.png', dpi=300, bbox_inches='tight')
    plt.show()


# ===================== 3. 执行可视化 =====================
if __name__ == '__main__':
    plot_transportation_network()
    print("可视化图片已保存为：交通分配可视化结果.png")