from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

OUT = Path('/workspace/ppt/SLIPE发展战略与商业模式规划/images')
OUT.mkdir(parents=True, exist_ok=True)
REG = '/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Regular.otf'
BOLD = '/usr/share/fonts/opentype/noto-cjk-otf/NotoSansCJKsc-Bold.otf'
PAPER = '#fbfbf8'
WHITE = '#ffffff'
INK = '#171717'
MUTED = '#66645e'
ACCENT = '#f47138'
AMBER = '#f5c542'
SOFT = '#fff0e7'
LINE = '#d8d2c8'
DARK = '#24211e'


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)


def wrap(draw, text, f, max_width):
    lines = []
    for raw in str(text).split('\n'):
        if not raw:
            lines.append('')
            continue
        line = ''
        for ch in raw:
            trial = line + ch
            if line and draw.textbbox((0, 0), trial, font=f)[2] > max_width:
                lines.append(line)
                line = ch
            else:
                line = trial
        if line:
            lines.append(line)
    return lines


def textbox(draw, box, text, size=28, color=INK, bold=False, align='left', valign='top', spacing=8):
    x0, y0, x1, y1 = box
    f = font(size, bold)
    lines = wrap(draw, text, f, x1 - x0)
    line_h = size + spacing
    total = len(lines) * line_h - spacing
    y = y0 if valign == 'top' else y0 + max(0, (y1 - y0 - total) / 2)
    for line in lines:
        w = draw.textbbox((0, 0), line, font=f)[2]
        x = x0 if align == 'left' else x0 + (x1 - x0 - w) / 2 if align == 'center' else x1 - w
        draw.text((x, y), line, font=f, fill=color)
        y += line_h
    return y


def panel(draw, box, fill=WHITE, outline=LINE, radius=12, width=2):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def arrow(draw, start, end, color=ACCENT, width=5, head=16):
    x1, y1 = start
    x2, y2 = end
    draw.line((x1, y1, x2, y2), fill=color, width=width)
    angle = math.atan2(y2-y1, x2-x1)
    pts = [
        (x2, y2),
        (x2-head*math.cos(angle-math.pi/6), y2-head*math.sin(angle-math.pi/6)),
        (x2-head*math.cos(angle+math.pi/6), y2-head*math.sin(angle+math.pi/6)),
    ]
    draw.polygon(pts, fill=color)


def canvas(w=1500, h=720, color=PAPER):
    im = Image.new('RGB', (w, h), color)
    return im, ImageDraw.Draw(im)


def save(im, name):
    im.save(OUT / name, optimize=True)


# 02 · Five-strategy sequence
im, d = canvas(1400, 700)
textbox(d, (50, 24, 1350, 70), '五项战略不是同时开工，而是一条逐级释放资源的路线', 28, MUTED, True)
rows = [
    ('01', '桌面根基', '插件 API · 基础功能 · 性能基准', '现在优先'),
    ('02', '三模块工作流', 'Notepad / Office / Media · 文件关联 · 共享 AI', '高频入口'),
    ('03', 'SLIPE CLI', '可审查任务 · 权限边界 · 桌面与云接续', '任务控制面'),
    ('04', 'WorkSpace → LipeSpace', '受限测试 · 释放与队列 · 确认后独享月租', '资源商业化'),
    ('05', 'Alien', 'Master / SubAgent · Visual SLAM · 离线学习', '独立研发关口'),
]
for i, (num, title, desc, tag) in enumerate(rows):
    y = 92 + i * 113
    fill = DARK if i == 4 else WHITE if i else SOFT
    panel(d, (52, y, 1348, y+92), fill=fill, outline=ACCENT if i in (0,4) else LINE)
    textbox(d, (76, y+19, 150, y+72), num, 38, ACCENT, True, valign='center')
    textbox(d, (172, y+13, 500, y+76), title, 28 if i == 3 else 34, WHITE if i == 4 else INK, True, valign='center')
    textbox(d, (520, y+14, 1110, y+78), desc, 25, '#d8d2c8' if i == 4 else MUTED, valign='center')
    textbox(d, (1130, y+15, 1318, y+76), tag, 23, ACCENT if i != 4 else AMBER, True, align='right', valign='center')
save(im, '02-strategy-sequence.png')

# 03 · Existing foundation and new capabilities
im, d = canvas(1500, 720)
textbox(d, (55, 25, 680, 65), '项目已具备的服务基础', 28, INK, True)
textbox(d, (1050, 25, 1445, 65), '规划新增能力', 28, ACCENT, True)
panel(d, (55, 90, 335, 560), fill=DARK, outline=DARK)
textbox(d, (82, 118, 308, 178), 'APP / 项目', 34, WHITE, True)
textbox(d, (82, 205, 308, 330), 'Flutter 项目\n代码编辑与\n云构建定位', 29, WHITE, spacing=14)
textbox(d, (82, 448, 308, 528), '可复用产品身份\n不直接等同于桌面成熟度', 21, '#d8d2c8')
services = [('账号体系', '注册 / 登录'), ('云端同步', '项目 / 设置 / 对话'), ('OAuth', 'Gitee / GitHub'), ('LLM 代理', '模型 / token 计积分'), ('社区教程', '内容与服务入口'), ('微信支付', '会员订单与回调')]
for i, (a,b) in enumerate(services):
    col, row = i % 2, i // 2
    x = 375 + col*290
    y = 90 + row*157
    panel(d, (x, y, x+265, y+132), fill=WHITE)
    textbox(d, (x+20, y+18, x+245, y+55), a, 28, INK, True)
    textbox(d, (x+20, y+66, x+245, y+112), b, 21, MUTED)
arrow(d, (970, 325), (1020, 325), ACCENT, 6, 18)
new_items = ['桌面性能与稳定性', '插件 API 与权限隔离', '文件后缀关联 / 多格式模块', 'CLI 与跨模块任务状态', '受限 WorkSpace / Alien 原型']
for i, t in enumerate(new_items):
    y = 90 + i*94
    panel(d, (1040, y, 1445, y+72), fill=SOFT, outline=ACCENT if i == 0 else LINE)
    textbox(d, (1064, y+10, 1420, y+60), t, 25, INK, i == 0, valign='center')
panel(d, (55, 604, 1445, 680), fill=SOFT, outline=ACCENT)
textbox(d, (85, 618, 1415, 665), '战略含义：复用账号、模型与支付底座；桌面体验、插件生态和云成本必须重新验证。', 28, INK, True, align='center')
save(im, '03-current-foundation.png')

# 04 · Industry shifts
im, d = canvas(1500, 700)
cols = [
    ('01', '本地编辑', 'Zed / Sublime / VS Code', '速度、插件与默认集成\n已有成熟选择', 'SLIPE：先建立可复测轻量基准'),
    ('02', 'AI 执行', 'Claude / Codex / Kimi', '竞争从对话走向\n跨入口代理与权限审查', 'SLIPE：做项目上下文与任务控制面'),
    ('03', '云开发', 'Codespaces 等', '环境标准化、预览与\n计算 / 存储计量成为组合', 'SLIPE：本地到临时云再到部署'),
    ('04', '收费结构', '订阅 · 席位 · 用量', '免费入口与资源付费\n可以同时存在', 'SLIPE：本地获客，AI / 云独立计量'),
]
for i, (num, title, examples, change, implication) in enumerate(cols):
    x = 40 + i*365
    panel(d, (x, 55, x+335, 580), fill=WHITE, outline=ACCENT if i == 3 else LINE)
    textbox(d, (x+22, 77, x+90, 125), num, 34, ACCENT, True)
    textbox(d, (x+22, 133, x+310, 180), title, 35, INK, True)
    textbox(d, (x+22, 198, x+310, 235), examples, 21, MUTED)
    d.line((x+22, 255, x+313, 255), fill=LINE, width=2)
    textbox(d, (x+22, 280, x+310, 390), change, 27, INK, spacing=12)
    panel(d, (x+18, 432, x+317, 552), fill=SOFT, outline=SOFT)
    textbox(d, (x+36, 452, x+299, 535), implication, 23, INK, True, valign='center')
    if i < 3:
        arrow(d, (x+337, 318), (x+360, 318), ACCENT, 4, 10)
panel(d, (40, 614, 1460, 674), fill=DARK, outline=DARK)
textbox(d, (65, 622, 1435, 664), '竞争焦点：不是单点功能数量，而是任务能否跨入口持续、环境能否复现、执行是否可控。', 26, WHITE, True, align='center')
save(im, '04-industry-shifts.png')

# 07 · Qualitative positioning map
im, d = canvas(1400, 700)
textbox(d, (55, 25, 1345, 65), '规划定性定位图｜非市场份额、非性能实测', 24, MUTED, True)
left, right, top, bottom = 130, 1320, 100, 570
panel(d, (790, 100, 1320, 295), fill=SOFT, outline=SOFT)
d.line((left, bottom, right, bottom), fill=INK, width=3)
d.line((left, bottom, left, top), fill=INK, width=3)
arrow(d, (right-30, bottom), (right, bottom), INK, 3, 12)
arrow(d, (left, top+30), (left, top), INK, 3, 12)
textbox(d, (left, 600, 410, 650), '单点工具', 25, MUTED)
textbox(d, (1070, 600, right, 650), '连续工作流 →', 25, MUTED, align='right')
textbox(d, (25, 92, 120, 155), '更轻量', 23, MUTED, align='right')
textbox(d, (25, 515, 120, 575), '更重度', 23, MUTED, align='right')
points = [
    ('Sublime', 285, 190), ('Zed', 510, 235), ('VS Code', 575, 465),
    ('Cursor', 780, 405), ('AI CLI 代表', 960, 340), ('Codespaces', 1130, 490),
]
for label, x, y in points:
    d.ellipse((x-10, y-10, x+10, y+10), fill=MUTED)
    textbox(d, (x-75, y+18, x+95, y+58), label, 22, MUTED, align='center')
# target star
cx, cy = 1110, 180
pts = []
for i in range(10):
    a = -math.pi/2 + i*math.pi/5
    r = 28 if i%2 == 0 else 13
    pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
d.polygon(pts, fill=ACCENT)
textbox(d, (915, 105, 1300, 155), 'SLIPE 目标位', 34, ACCENT, True, align='center')
textbox(d, (880, 220, 1300, 272), '轻量本地 + 跨模块 / 云接力', 25, INK, True, align='center')
textbox(d, (180, 525, 685, 560), '位置为战略判断，需以性能与用户研究校正', 20, MUTED)
save(im, '07-positioning-map.png')

# 10 · CLI workflow
im, d = canvas(1500, 720)
panel(d, (55, 40, 1445, 125), fill=DARK, outline=DARK)
textbox(d, (82, 60, 1080, 108), '$ slipe run “检查项目并准备预览”', 28, WHITE)
textbox(d, (1100, 63, 1415, 106), '交互示意｜非现有命令', 20, AMBER, align='right')
steps = [
    ('01', '读取项目', '文件 / 设置 / 历史上下文'),
    ('02', '计划与 diff', '先展示将做什么'),
    ('03', '审批执行', '写文件 / Shell 默认确认'),
    ('04', '桌面预览', 'Notepad / Office / Media 接续'),
    ('05', '云端验证', 'WorkSpace 配额内运行'),
]
for i, (num, title, desc) in enumerate(steps):
    x = 45 + i*294
    panel(d, (x, 205, x+250, 405), fill=SOFT if i in (1,2) else WHITE, outline=ACCENT if i == 2 else LINE)
    textbox(d, (x+20, 224, x+80, 264), num, 28, ACCENT, True)
    textbox(d, (x+20, 273, x+230, 315), title, 30, INK, True)
    textbox(d, (x+20, 326, x+230, 388), desc, 21, MUTED, align='left')
    if i < 4:
        arrow(d, (x+253, 305), (x+286, 305), ACCENT, 4, 12)
guards = [('权限边界', '最小授权，敏感操作可撤销'), ('任务可审查', '计划、diff、日志与结果留痕'), ('云端有边界', '配额、队列、释放与成本可见')]
for i, (title, desc) in enumerate(guards):
    x = 55 + i*480
    panel(d, (x, 495, x+440, 625), fill=WHITE)
    textbox(d, (x+22, 515, x+418, 553), title, 27, INK, True)
    textbox(d, (x+22, 562, x+418, 610), desc, 21, MUTED)
textbox(d, (55, 657, 1445, 700), '差异化来自桌面项目与云端任务的连续状态，不来自“再做一个终端聊天入口”。', 25, ACCENT, True, align='center')
save(im, '10-cli-workflow.png')

# 13 · Alien decision model redraw
im, d = canvas(1500, 760)
textbox(d, (55, 18, 1445, 58), '用户设想重绘｜组件选型与架构均为研发假设，待原型验证', 23, MUTED, True)
# Reflex layer
panel(d, (95, 82, 1405, 205), fill=DARK, outline=DARK)
textbox(d, (120, 102, 345, 160), '反射层', 36, WHITE, True, valign='center')
panel(d, (365, 103, 790, 183), fill=WHITE, outline=WHITE)
textbox(d, (390, 115, 765, 172), 'YOLO V11\n目标检测候选', 25, INK, True, align='center', valign='center')
panel(d, (820, 103, 1375, 183), fill=WHITE, outline=WHITE)
textbox(d, (845, 115, 1350, 172), '三阶贝塞尔曲线 + Perlin 模拟\n平滑动作候选', 24, INK, align='center', valign='center')
arrow(d, (750, 207), (750, 245), ACCENT, 5, 14)
# Short perception
panel(d, (230, 250, 1270, 355), fill=SOFT, outline=ACCENT)
textbox(d, (255, 270, 480, 330), '短感知层', 34, INK, True, valign='center')
textbox(d, (505, 272, 1235, 330), '小 CNN + 轻量 RNN｜短时状态与动作连续性', 28, INK, align='center', valign='center')
# Visual SLAM center and long/operational layers
panel(d, (50, 450, 540, 650), fill=WHITE, outline=LINE)
textbox(d, (75, 470, 515, 515), '决策性长感知层', 30, INK, True, align='center')
textbox(d, (90, 535, 500, 625), 'Mamba\n兼顾流式推理与长程建模', 27, MUTED, align='center')
panel(d, (960, 450, 1450, 650), fill=WHITE, outline=LINE)
textbox(d, (985, 470, 1425, 515), '运营性感知层', 30, INK, True, align='center')
textbox(d, (1000, 530, 1410, 630), 'Episode Buffer\n空间向量数据库\n任务经验检索', 25, MUTED, align='center')
panel(d, (605, 425, 895, 625), fill=DARK, outline=DARK)
textbox(d, (630, 450, 870, 540), '2.5D\nVisual SLAM', 36, WHITE, True, align='center')
textbox(d, (635, 552, 865, 600), '桌面态势图 / 空间抽象', 21, AMBER, align='center')
arrow(d, (680, 357), (680, 410), ACCENT, 5, 14)
arrow(d, (820, 357), (820, 410), ACCENT, 5, 14)
textbox(d, (600, 368, 900, 410), '态势图对接', 22, ACCENT, True, align='center')
arrow(d, (600, 535), (545, 535), ACCENT, 5, 14)
arrow(d, (900, 535), (955, 535), ACCENT, 5, 14)
panel(d, (50, 688, 1450, 742), fill=SOFT, outline=SOFT)
textbox(d, (75, 696, 1425, 735), '任务经验进入 Episode Buffer → 离线评估 / 自我微调候选 → 审核发布 → 可回滚', 24, INK, True, align='center')
save(im, '13-alien-decision-model.png')

# 15 · Growth loop
im, d = canvas(1200, 700)
center = (600, 355)
d.ellipse((440, 235, 760, 475), fill=DARK, outline=DARK)
textbox(d, (475, 275, 725, 430), '北极星指标\n每周完成的\n跨模块任务数', 31, WHITE, True, align='center', valign='center')
nodes = [
    ((450, 45, 750, 160), '文件关联安装', '轻量打开第一个文件'),
    ((835, 170, 1160, 295), '高频本地任务', '编辑 / 查看 / AI 处理'),
    ((780, 500, 1130, 625), '成果与模板分享', '插件 / CLI 示例 / 教程'),
    ((70, 500, 420, 625), '新用户导入', '社区内容与同伴推荐'),
    ((40, 170, 365, 295), '任务价值提升', 'CLI 与 WorkSpace 接续'),
]
for i, (box, title, desc) in enumerate(nodes):
    panel(d, box, fill=SOFT if i == 0 else WHITE, outline=ACCENT if i == 0 else LINE)
    x0,y0,x1,y1 = box
    textbox(d, (x0+18,y0+16,x1-18,y0+55), title, 28, INK, True, align='center')
    textbox(d, (x0+18,y0+65,x1-18,y1-14), desc, 20, MUTED, align='center')
arrow(d, (755, 125), (900, 175), ACCENT, 5, 15)
arrow(d, (1050, 305), (1010, 495), ACCENT, 5, 15)
arrow(d, (775, 585), (425, 585), ACCENT, 5, 15)
arrow(d, (180, 495), (145, 305), ACCENT, 5, 15)
arrow(d, (300, 165), (485, 120), ACCENT, 5, 15)
textbox(d, (390, 650, 810, 690), '增长前提：每一环都由真实任务价值驱动', 21, MUTED, align='center')
save(im, '15-growth-loop.png')

# 16 · Stage gates
im, d = canvas(1500, 720)
textbox(d, (55, 25, 1445, 68), '不以未经验证的日期承诺推进，以退出条件释放下一阶段资源', 26, MUTED, True)
stages = [
    ('A', '桌面根基', '性能基准\n插件 API / 权限\n基础模块与文件关联', '核心任务稳定\n出现真实复访信号'),
    ('B', '任务连接', '共享 AI 与任务状态\nSLIPE CLI\n桌面跨模块接续', '跨模块任务可追踪\n权限与日志可审查'),
    ('C', '云端接力', 'WorkSpace 受限测试\n配额 / 队列 / 释放\nLipeSpace 部署转化', '单位经济可成立\n安全与转化通过验证'),
    ('D', 'Alien 研发', '实时操作原型\nVisual SLAM 基准\n离线学习与回滚', '延迟 / 成功 / 安全达标\n再扩大投入'),
]
for i, (letter, title, actions, gate) in enumerate(stages):
    x = 40 + i*365
    fill = DARK if i == 3 else WHITE
    panel(d, (x, 100, x+330, 650), fill=fill, outline=ACCENT if i in (0,3) else LINE)
    textbox(d, (x+22, 122, x+90, 170), letter, 40, ACCENT, True)
    textbox(d, (x+22, 184, x+308, 232), title, 34, WHITE if i == 3 else INK, True)
    textbox(d, (x+22, 265, x+308, 420), actions, 25, '#d8d2c8' if i == 3 else MUTED, spacing=15)
    panel(d, (x+18, 475, x+312, 620), fill=SOFT if i != 3 else '#332d28', outline=ACCENT)
    textbox(d, (x+36, 492, x+294, 530), '阶段关口', 22, ACCENT, True)
    textbox(d, (x+36, 540, x+294, 605), gate, 22, WHITE if i == 3 else INK, True, spacing=10)
    if i < 3:
        arrow(d, (x+333, 370), (x+360, 370), ACCENT, 4, 10)
save(im, '16-stage-gates.png')

print('Generated 8 diagram assets in', OUT)
