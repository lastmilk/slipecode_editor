from pathlib import Path

TEMPLATE = Path('/data/user/skills/ppt-page/assets/template.html')
OUT = Path('/workspace/ppt/SLIPE发展战略与商业模式规划/SLIPE发展战略与商业模式规划.html')
TOTAL = 18

CSS = r'''
    /* SLIPE brand layer: Docket Gold structure with verified logo orange. */
    :root {
      --paper: #fbfbf8;
      --ink: #171717;
      --muted: #66645e;
      --accent: #f47138;
      --accent-2: #f5c542;
      --accent-soft: rgba(244,113,56,0.12);
      --font-display: "Noto Sans CJK SC", "Microsoft YaHei UI", "PingFang SC", sans-serif;
      --font-body: "Noto Sans CJK SC", "Microsoft YaHei UI", "PingFang SC", sans-serif;
      --font-zh: "Noto Sans CJK SC", "Microsoft YaHei UI", "PingFang SC", sans-serif;
      --font-mono: "IBM Plex Mono", "Noto Sans Mono CJK SC", Menlo, Consolas, monospace;
      --hairline: #d8d2c8;
      --slide-pad: 52px 62px;
      --stage-gap: 22px;
      --content-gap: 20px;
      --section-gap: 18px;
      --block-gap: 18px;
      --block-pad: 20px;
      --panel-radius: 8px;
      --panel-border: 1px solid #d8d2c8;
      --title-size: 50px;
      --title-leading: 1.12;
      --lead-size: 25px;
      --lead-width: 1200px;
    }
    .slide-stage { background-color: var(--paper); }
    .slide-frame.theme-ink { --paper: #171717; --ink: #fbfbf8; --muted: #c8c1b7; --hairline: #5d554c; }
    .slide-kicker {
      color: var(--muted); font-family: var(--font-mono); font-size: 19px;
      font-weight: 700; line-height: 1.2; letter-spacing: 0;
      display: flex; align-items: center; justify-content: space-between;
    }
    .slide-title { font-weight: 800; --title-width: 100%; }
    .slide-title.title-sm { --title-size: 48px; --title-leading: 1.25; padding-bottom: 4px; }
    .slide-lead { max-width: 1250px; font-size: 24px; line-height: 1.35; }
    .caption a { color: #8a4a25; text-decoration: underline; text-underline-offset: 2px; }
    .s-layout { display: grid; grid-template-rows: auto auto minmax(0,1fr); gap: 18px; align-content: stretch; }
    .s-layout.no-lead { grid-template-rows: auto minmax(0,1fr); }
    .s-layout.title-only { grid-template-rows: minmax(0,1fr); }
    .s-split { display: grid; grid-template-columns: minmax(0,1fr) minmax(0,1fr); gap: 26px; min-height: 0; }
    .s-split.left-wide { grid-template-columns: minmax(0,1.15fr) minmax(0,.85fr); }
    .s-split.right-wide { grid-template-columns: minmax(0,.86fr) minmax(0,1.14fr); }
    .s-split.ratio-40 { grid-template-columns: minmax(0,.72fr) minmax(0,1.28fr); }
    .s-split.ratio-60 { grid-template-columns: minmax(0,1.28fr) minmax(0,.72fr); }
    .s-stack { display: grid; gap: 14px; min-height: 0; }
    .s-stack.three { grid-template-rows: repeat(3,minmax(0,1fr)); }
    .s-stack.four { grid-template-rows: repeat(4,minmax(0,1fr)); }
    .s-grid-2 { display: grid; grid-template-columns: repeat(2,minmax(0,1fr)); gap: 16px; min-height: 0; }
    .s-grid-3 { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 16px; min-height: 0; }
    .s-grid-4 { display: grid; grid-template-columns: repeat(4,minmax(0,1fr)); gap: 16px; min-height: 0; }
    .s-panel {
      min-width: 0; min-height: 0; padding: 20px 22px; border: 1px solid var(--hairline);
      border-radius: 8px; background: #ffffff; color: var(--ink);
    }
    .s-panel.soft { background: #fff0e7; border-color: #f1c4aa; }
    .s-panel.dark { background: #24211e; border-color: #24211e; color: #fbfbf8; }
    .theme-ink .s-panel { background: #24211e; border-color: #5d554c; color: #fbfbf8; }
    .s-panel h3 { margin: 0 0 9px; font-size: 27px; line-height: 1.18; font-weight: 800; }
    .s-panel p { margin: 0; color: var(--muted); font-size: 21px; line-height: 1.32; }
    .theme-ink .s-panel p { color: #c8c1b7; }
    .s-panel .s-small { font-size: 18px; }
    .s-label { color: var(--accent); font-family: var(--font-mono); font-size: 17px; font-weight: 800; margin-bottom: 8px; }
    .s-num { color: var(--accent); font-family: var(--font-mono); font-size: 42px; line-height: 1; font-weight: 800; }
    .s-decision { display: grid; grid-template-columns: 52px minmax(0,1fr); gap: 16px; align-items: start; }
    .s-decision h3 { margin-bottom: 7px; }
    .s-media { min-width: 0; min-height: 0; height: 100%; overflow: hidden; border-radius: 8px; background: #ffffff; border: 1px solid var(--hairline); }
    .s-media img { width: 100%; height: 100%; object-fit: contain; }
    .s-media.cover img { object-fit: cover; }
    .s-media.no-border { border: 0; background: transparent; }
    .s-visual-stack { display: grid; grid-template-rows: minmax(0,1fr) auto; gap: 15px; min-height: 0; }
    .s-strip { padding: 17px 22px; border-radius: 8px; background: #24211e; color: #fbfbf8; font-size: 23px; line-height: 1.3; font-weight: 700; }
    .s-strip.soft { background: #fff0e7; color: #171717; border: 1px solid #f1c4aa; }
    .theme-ink .s-strip { background: #f47138; color: #171717; }
    .s-quote { margin: 0; color: var(--accent); font-size: 30px; line-height: 1.25; font-weight: 800; }
    .s-list { margin: 0; padding: 0; list-style: none; display: grid; gap: 9px; font-size: 20px; line-height: 1.28; }
    .s-list li { position: relative; padding-left: 20px; }
    .s-list li::before { content: ""; position: absolute; left: 0; top: .55em; width: 7px; height: 7px; background: var(--accent); border-radius: 50%; }
    .s-mini-grid { display: grid; grid-template-columns: repeat(2,minmax(0,1fr)); gap: 12px; }
    .s-pills { display: flex; flex-wrap: wrap; gap: 12px; }
    .s-pill { padding: 9px 15px; border: 1px solid var(--hairline); border-radius: 8px; background: #fff; color: var(--ink); font-size: 20px; font-weight: 700; }
    .s-pill.orange { background: #fff0e7; border-color: #f1c4aa; color: #9b431c; }
    .s-table-wrap { min-height: 0; overflow: hidden; border-top: 2px solid var(--ink); }
    .s-table { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 19px; line-height: 1.25; }
    .s-table th { padding: 11px 12px; color: var(--muted); background: #f2eee7; border-bottom: 1px solid var(--hairline); font-family: var(--font-mono); font-size: 16px; text-align: left; }
    .s-table td { padding: 11px 12px; border-bottom: 1px solid var(--hairline); vertical-align: top; }
    .s-table td:first-child { font-weight: 800; }
    .s-table .accent-cell { color: #9b431c; background: #fff0e7; }
    .s-swot { display: grid; grid-template-columns: repeat(2,minmax(0,1fr)); grid-template-rows: repeat(2,minmax(0,1fr)); gap: 14px; min-height: 0; }
    .s-swot .s-panel { padding: 17px 20px; }
    .s-swot h3 { display: flex; align-items: baseline; gap: 12px; margin-bottom: 8px; }
    .s-swot h3 span { color: var(--accent); font-family: var(--font-mono); font-size: 34px; }
    .s-swot .s-list { font-size: 19px; gap: 6px; }
    .s-flow-steps { display: grid; gap: 10px; min-height: 0; }
    .s-flow-step { display: grid; grid-template-columns: 44px minmax(0,1fr); gap: 14px; align-items: center; padding: 12px 16px; border: 1px solid var(--hairline); border-radius: 8px; background: #fff; }
    .s-flow-step .s-num { font-size: 28px; }
    .s-flow-step h3 { margin: 0 0 3px; font-size: 23px; }
    .s-flow-step p { margin: 0; color: var(--muted); font-size: 18px; }
    .s-price-grid { display: grid; grid-template-columns: repeat(4,minmax(0,1fr)); gap: 16px; }
    .s-price { position: relative; padding: 22px; min-height: 280px; border: 1px solid var(--hairline); border-radius: 8px; background: #fff; }
    .s-price.recommended { border: 2px solid var(--accent); background: #fff0e7; }
    .s-price h3 { margin: 0; font-size: 28px; }
    .s-price .price { margin: 16px 0 12px; font-family: var(--font-display); font-size: 46px; line-height: 1; font-weight: 800; }
    .s-price .price small { font-size: 20px; color: var(--muted); font-weight: 500; }
    .s-price p { margin: 0 0 12px; color: var(--muted); font-size: 19px; line-height: 1.35; }
    .s-price .tag { display: inline-block; margin-top: 8px; color: #9b431c; font-size: 16px; font-family: var(--font-mono); font-weight: 800; }
    .s-formula { display: grid; grid-template-columns: auto minmax(0,1fr); gap: 20px; align-items: center; padding: 18px 22px; border-radius: 8px; background: #24211e; color: #fff; }
    .s-formula strong { color: var(--accent-2); font-size: 25px; }
    .s-formula span { font-size: 22px; line-height: 1.35; }
    .s-opportunities { display: grid; grid-template-columns: repeat(3,minmax(0,1fr)); gap: 14px; }
    .s-opportunity { padding: 15px 18px; border-radius: 8px; background: #fff0e7; border: 1px solid #f1c4aa; font-size: 21px; line-height: 1.3; font-weight: 700; }
    .s-close { display: grid; grid-template-columns: minmax(0,1.05fr) minmax(0,.95fr); gap: 42px; min-height: 0; align-items: center; }
    .s-close-logo { width: 104px; height: 104px; object-fit: cover; border-radius: 8px; margin-bottom: 28px; }
    .s-close-title { margin: 0; max-width: 760px; font-size: 54px; line-height: 1.16; font-weight: 800; }
    .s-close-sub { margin: 24px 0 0; max-width: 690px; color: #c8c1b7; font-size: 24px; line-height: 1.4; }
    .s-cover-brand { display: flex; align-items: center; gap: 18px; margin-bottom: 26px; }
    .s-cover-brand img { width: 86px; height: 86px; object-fit: cover; border-radius: 8px; }
    .s-cover-brand span { font-family: var(--font-mono); font-size: 25px; font-weight: 800; }
    .s-cover-title { margin: 0; max-width: 810px; color: #171717; font-size: 76px; line-height: 1.08; font-weight: 800; }
    .s-cover-sub { margin: 24px 0 30px; max-width: 690px; color: #4e4a44; font-size: 28px; line-height: 1.4; }
    .s-cover-tags { display: flex; flex-wrap: wrap; gap: 12px; max-width: 800px; }
    .s-cover-tags span { padding: 10px 16px; border: 1px solid #b8afa2; border-radius: 8px; background: rgba(251,251,248,.88); color: #171717; font-size: 19px; font-weight: 700; }
    .photo-slide .slide-stage { background: transparent; }
    .photo-slide .bleed-photo img { width: 100%; height: 100%; object-fit: cover; }
    .photo-slide .photo-scrim { background: rgba(251,251,248,.08); }
    .cover-over-photo { align-content: center; }
    .s-source { margin: 0; color: var(--muted); font-size: 16px; line-height: 1.3; }
    .s-mono { font-family: var(--font-mono); }
    .s-accent { color: var(--accent); }
'''

slides = []

def add(n, aria, kicker, body, caption, theme='theme-paper'):
    slides.append(f'''<article class="deck-card">
        <section class="slide-frame {theme}" aria-label="{aria}">
          <div class="page-badge">{n}/{TOTAL}</div>
          <div class="slide-stage">
            <div class="slide-kicker">{kicker}</div>
            {body}
          </div>
        </section>
        <details class="caption" open><summary>Slide notes</summary><p>{caption}</p></details>
      </article>''')

# 01 Cover
slides.append('''<article class="deck-card">
  <section class="slide-frame theme-paper photo-slide" aria-label="SLIPE 发展战略与商业模式规划封面">
    <div class="page-badge">1/18</div>
    <div class="bleed-photo" aria-hidden="true"><img src="images/01-desktop-hero.jpg" alt=""></div>
    <div class="photo-scrim"></div>
    <div class="slide-stage">
      <div class="slide-kicker"><span>SLIPE / STRATEGY &amp; BUSINESS MODEL</span><span>2026.11 · 规划汇报</span></div>
      <div class="slide-content cover-over-photo" data-density="airy">
        <div>
          <div class="s-cover-brand"><img src="images/00-slipe-logo.jpg" alt="SLIPE 项目 Logo"><span>SLIPE</span></div>
          <h2 class="s-cover-title">发展战略与<br>商业模式规划</h2>
          <p class="s-cover-sub">从手机端编辑器转向桌面工作流，<br>以 AI 与云服务放大长期价值。</p>
          <div class="s-cover-tags"><span>桌面优先</span><span>轻量多格式模块</span><span>CLI 控制面</span><span>云端接力</span><span>Alien 长期研发</span></div>
        </div>
      </div>
    </div>
  </section>
  <details class="caption" open><summary>Slide notes</summary><p>汇报要点：本次讨论的是未来资源顺序与商业边界，不是现有业绩复盘。图像：基于项目描述生成的桌面产品概念图，非现有产品截图；SLIPE Logo 来自工作区项目资产。</p></details>
</article>''')

add(2, '管理层摘要', '01 / EXECUTIVE SUMMARY', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">先做桌面工作流，再扩云与全自动代理</h2>
  <p class="slide-lead">三项管理决策，把五项战略从“并列愿望”改成“有先后、有退出条件”的投资组合。</p>
  <div class="s-split ratio-40">
    <div class="s-stack three">
      <div class="s-panel soft"><div class="s-decision"><div class="s-num">01</div><div><h3>资源转向桌面</h3><p>不再围绕手机端编辑器扩张重功能；优先桌面插件 API、稳定性与基础体验。</p></div></div></div>
      <div class="s-panel"><div class="s-decision"><div class="s-num">02</div><div><h3>做工作流，不堆产品</h3><p>Notepad / Office / Media / CLI 共享文件上下文、AI、权限与任务状态。</p></div></div></div>
      <div class="s-panel"><div class="s-decision"><div class="s-num">03</div><div><h3>商业化跟随资源消耗</h3><p>本地功能低门槛获客；AI、云资源与独享主机分别计量；Alien 独立过研发关口。</p></div></div></div>
    </div>
    <figure class="s-media no-border"><img src="images/02-strategy-sequence.png" alt="SLIPE 五项战略的优先级与资源释放顺序"></figure>
  </div>
</div>''', '汇报要点：建议批准“桌面 → 模块与 CLI → 云 → Alien”的资源顺序，而非五线并行。来源/假设：战略顺序为本次规划建议；图中“现在优先”等标签不代表已批准排期。')

add(3, '项目背景与现有基础', '02 / PROJECT BASELINE', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">服务底座可复用，桌面能力不能被默认继承</h2>
  <p class="slide-lead">现有账号、同步、模型代理与支付基础可减少重复建设；性能、插件和多格式工作流仍需从零验证。</p>
  <div class="s-split ratio-40">
    <div class="s-stack">
      <div class="s-panel soft"><div class="s-label">已能从项目资料确认</div><ul class="s-list"><li>Flutter 项目，描述包含代码编辑与云构建</li><li>账号、项目与偏好同步、AI 对话同步</li><li>Gitee / GitHub OAuth 与 LLM 代理</li><li>签到积分、社区教程、微信支付接口</li></ul></div>
      <div class="s-panel"><div class="s-label">不能据此宣称</div><ul class="s-list"><li>桌面端启动、内存与大文件性能已达标</li><li>插件 API、文件关联或三模块已经交付</li><li>用户规模、留存、收入或 Alien 成功率</li></ul></div>
      <div class="s-strip">复用服务底座，重验桌面产品。</div>
    </div>
    <figure class="s-media"><img src="images/03-current-foundation.png" alt="SLIPE 当前服务基础与规划新增能力的边界"></figure>
  </div>
</div>''', '汇报要点：把“已有后端基础”与“待建桌面能力”分开，可避免把规划包装成现状。来源：工作区 pubspec.yaml 与 backend/README.md；未获得可审计的运营、性能和收入数据。')

add(4, '行业变化', '03 / MARKET CONTEXT', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">竞争焦点已变成“本地入口 × AI 执行 × 云环境”</h2>
  <p class="slide-lead">成熟产品分别占据编辑、代理和云环境；SLIPE 的机会在于连接任务，而不是复制每个单点。</p>
  <div class="s-visual-stack">
    <figure class="s-media no-border"><img src="images/04-industry-shifts.png" alt="本地编辑、AI 执行、云开发与收费结构的变化及 SLIPE 含义"></figure>
    <div class="s-strip soft">战略含义：同一项目状态必须能穿过文件、AI、CLI 与云端；否则只是多个孤立工具。</div>
  </div>
</div>''', '汇报要点：行业证据支持“连续工作流”的方向，但不能证明 SLIPE 已有需求。来源：<a href="https://code.visualstudio.com/docs/supporting/faq?ref=codebldr">VS Code FAQ</a>、<a href="https://claude.com/product/claude-code">Claude Code</a>、<a href="https://developers.openai.com/codex/cli">Codex CLI</a>、<a href="https://github.co.jp/features/codespaces">GitHub Codespaces</a>。')

add(5, 'SWOT 分析', '04 / SWOT', '''<div class="slide-content s-layout no-lead" data-density="dense">
  <h2 class="slide-title title-sm">优势在基础复用，短板在桌面验证；机会不在“市场空白”</h2>
  <div class="s-visual-stack">
    <div class="s-swot">
      <div class="s-panel soft"><h3><span>S</span> 优势｜可复用底座</h3><ul class="s-list"><li>账号、同步、OAuth 与模型代理已有基础</li><li>积分与支付接口缩短商业化管线</li><li>社区与教程可承接内容分发</li></ul></div>
      <div class="s-panel"><h3><span>W</span> 短板｜缺少验证</h3><ul class="s-list"><li>桌面性能与插件稳定性尚无可审计基准</li><li>多模块共享状态增加工程复杂度</li><li>缺少留存、支付意愿与云成本数据</li></ul></div>
      <div class="s-panel"><h3><span>O</span> 机会｜组合差异</h3><ul class="s-list"><li>轻量多格式文件入口与 AI 操作结合</li><li>本地任务到受限云测试再到部署</li><li>本地化、权限审计与工作流接续</li></ul></div>
      <div class="s-panel"><h3><span>T</span> 威胁｜多层夹击</h3><ul class="s-list"><li>Zed、Sublime、VS Code、Cursor 已占入口</li><li>Claude、Codex、Kimi 已有终端代理</li><li>云成本、安全滥用与 Alien 技术不确定性</li></ul></div>
    </div>
    <div class="s-strip">SO：以组合工作流建立差异　｜　WO：先用性能、复访与成本数据关掉关键短板</div>
  </div>
</div>''', '汇报要点：SWOT 是基于项目代码与公开竞品的规划判断，不是用户调研结论。尤其不能把“国内 CLI 缺失”列为机会；Kimi Code CLI 已有正式产品与文档。')

add(6, '竞品对比', '05 / COMPETITIVE LANDSCAPE', '''<div class="slide-content s-layout no-lead" data-density="dense">
  <h2 class="slide-title title-sm">避开三条同质正面战：通用编辑器、通用 CLI、孤立云主机</h2>
  <div class="s-visual-stack">
    <div class="s-table-wrap"><table class="s-table">
      <colgroup><col style="width:17%"><col style="width:25%"><col style="width:25%"><col style="width:33%"></colgroup>
      <thead><tr><th>代表产品 / 组合</th><th>用户选择理由</th><th>对 SLIPE 的直接压力</th><th>SLIPE 应采取的动作</th></tr></thead>
      <tbody>
        <tr><td>Zed</td><td>原生速度、默认协作与 AI 集成</td><td>“轻量 + 内置 AI”已有对标</td><td class="accent-cell">公开可复测性能基准，叠加多格式文件任务</td></tr>
        <tr><td>Sublime Text</td><td>极简体验、成熟插件与低迁移成本</td><td>用户习惯与扩展生态形成壁垒</td><td class="accent-cell">先覆盖高频任务，不承诺全面替代</td></tr>
        <tr><td>VS Code + Copilot</td><td>免费入口、稳定扩展 API、AI 与云组合</td><td>完整生态难以正面复刻</td><td class="accent-cell">保持稳定插件接口，但限制 IDE 功能边界</td></tr>
        <tr><td>Cursor</td><td>编辑器、云代理、代码审查与团队治理</td><td>订阅与企业治理已产品化</td><td class="accent-cell">将团队权限、审计与用量治理留作高阶价值</td></tr>
        <tr><td>Claude / Codex / Kimi</td><td>跨入口代理、权限确认、开源或多模型路径</td><td>通用终端代理并非国内空白</td><td class="accent-cell">以本地文件上下文和桌面云接续差异化</td></tr>
        <tr><td>Codespaces</td><td>标准化环境、预览、端口与资源计费</td><td>临时云环境已有成熟参照</td><td class="accent-cell">突出受限测试到正式部署的可追踪接力</td></tr>
      </tbody>
    </table></div>
    <div class="s-strip soft">收费参照：编辑器可免费获客；AI 以订阅 / 席位 / 用量承接；云以计算与存储计量。</div>
  </div>
</div>''', '汇报要点：本页只比较已获取官方正文的代表产品，不做市场份额或完整排名。来源：<a href="https://zed.dev/compare/sublime">Zed vs. Sublime</a>、<a href="https://code.visualstudio.com/docs/supporting/faq?ref=codebldr">VS Code</a>、<a href="https://cursor.com/pricing">Cursor</a>、<a href="https://claude.com/product/claude-code">Claude Code</a>、<a href="https://developers.openai.com/codex/cli">Codex CLI</a>、<a href="https://moonshotai.github.io/kimi-code/zh/guides/getting-started">Kimi Code CLI</a>、<a href="https://github.co.jp/features/codespaces">Codespaces</a>。')

add(7, '竞争定位', '06 / POSITIONING', '''<div class="slide-content s-layout no-lead" data-density="compact">
  <h2 class="slide-title title-sm">目标位置：轻量本地 + 连续工作流，而非更小的完整 IDE</h2>
  <div class="s-split left-wide">
    <figure class="s-media no-border"><img src="images/07-positioning-map.png" alt="SLIPE 与代表产品的定性战略定位图"></figure>
    <div class="s-stack three">
      <div class="s-panel soft"><div class="s-label">轻，不是少做</div><h3>把高频文件任务做快</h3><p>用启动、内存、大文件响应和任务完成路径定义轻量。</p></div>
      <div class="s-panel"><div class="s-label">强，不是全做</div><h3>让上下文可以接续</h3><p>文件、AI、CLI 与云端共享项目状态和权限记录。</p></div>
      <div class="s-panel"><div class="s-label">定位必须可校正</div><h3>以基准和用户研究复验</h3><p>该图只是战略假设，不代表性能实测、份额或用户偏好。</p></div>
    </div>
  </div>
</div>''', '汇报要点：SLIPE 应占据“轻量本地 + 连续工作流”的目标位。来源/假设：定位为基于竞品的定性规划，不是量化评分；后续需要以统一设备、统一任务与真实用户研究校正。')

add(8, '战略一：桌面优先', '07 / STRATEGY 1 · DESKTOP FIRST', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">战略 1｜把“比 VS Code 轻，比纯文本强”写成验收合同</h2>
  <p class="slide-lead">工作重心全面转向桌面插件生态与现有基础功能完善；不以功能总量追赶完整 IDE。</p>
  <div class="s-split right-wide">
    <div class="s-stack three">
      <div class="s-panel soft"><div class="s-label">必须有</div><h3>轻量核心与稳定接口</h3><p>快速文本编辑、文件关联、插件 API、权限隔离、基础 AI 操作。</p></div>
      <div class="s-panel"><div class="s-label">明确不做</div><h3>不全量复刻完整 IDE</h3><p>不继续扩张手机端重编辑器；不接受无边界插件权限与功能蔓延。</p></div>
      <div class="s-panel"><div class="s-label">验收方式</div><h3>建立可重复基准</h3><p>统一设备测启动、内存、大文件响应；验证插件故障隔离与核心任务稳定性。</p></div>
    </div>
    <div class="s-visual-stack">
      <figure class="s-media cover"><img src="images/01-desktop-hero.jpg" alt="SLIPE 轻量桌面编辑器概念图"></figure>
      <div class="s-strip">先完善桌面基础，再扩插件数量；先定义边界，再谈生态。</div>
    </div>
  </div>
</div>''', '汇报要点：战略 1 的核心不是口号，而是“必有 / 不做 / 验收”。图像：生成的桌面概念图，非产品截图。性能指标此处只定义测量维度，不虚构目标数值。')

add(9, '战略二：桌面全生态', '08 / STRATEGY 2 · MODULAR WORKFLOW', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">战略 2｜三个轻量模块，共享一套 AI 与任务状态</h2>
  <p class="slide-lead">通过文件后缀关联获得分发入口；Notepad、Office、Media 是分工，不是三个孤立应用。</p>
  <div class="s-split">
    <figure class="s-media"><img src="images/08-modular-desktop.jpg" alt="SLIPE Notepad、Office、Media 一体化桌面工作流概念图"></figure>
    <div class="s-stack four">
      <div class="s-panel soft"><div class="s-label">SLIPE NOTEPAD</div><h3>文本编辑与 AI 改写</h3><p>快速打开、编辑、摘要、转换与项目上下文接续。</p></div>
      <div class="s-panel"><div class="s-label">SLIPE OFFICE</div><h3>Office 文档查看与理解</h3><p>优先查看、提取、问答与格式转换，再按需求扩编辑。</p></div>
      <div class="s-panel"><div class="s-label">SLIPE MEDIA</div><h3>媒体查看与内容理解</h3><p>预览、元信息、截图 / 转写等 AI 任务按能力逐步验证。</p></div>
      <div class="s-strip soft">共享层：文件索引 · AI 任务 · 账号 · 权限 · 插件 API · 任务历史</div>
    </div>
  </div>
</div>''', '汇报要点：文件关联是获客入口，共享任务状态才是一体化价值。图像：生成的模块化桌面概念图，非现有产品界面。Office 与 Media 功能按“查看与理解优先”控制首期范围。')

add(10, '战略三：SLIPE CLI', '09 / STRATEGY 3 · CLI', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">战略 3｜不做“国内空白”，做本地到云的可审查控制面</h2>
  <p class="slide-lead">轻量化体验只是门槛；差异化应落在项目上下文、权限审计和桌面 / WorkSpace 接续。</p>
  <figure class="s-media no-border"><img src="images/10-cli-workflow.png" alt="SLIPE CLI 从项目上下文到审批执行、桌面预览与云端验证的工作流"></figure>
</div>''', '汇报要点：建议把“补全国内 CLI 缺失”改为“补全本地工作流的差异化 CLI”。来源：<a href="https://moonshotai.github.io/kimi-code/zh/guides/getting-started">Kimi Code CLI</a> 已证明国内存在正式产品；<a href="https://developers.openai.com/codex/cli">Codex CLI</a> 与 <a href="https://claude.com/product/claude-code">Claude Code</a> 提供权限和跨入口参照。图中命令为交互示意。')

add(11, '战略四：WorkSpace 与 LipeSpace', '10 / STRATEGY 4 · CLOUD RELAY', '''<div class="slide-content s-layout no-lead" data-density="compact">
  <h2 class="slide-title title-sm">战略 4｜临时 WorkSpace 验证价值，确认后再升级 LipeSpace</h2>
  <div class="s-split">
    <div class="s-visual-stack">
      <figure class="s-media cover"><img src="images/11-cloud-workspace.jpg" alt="SLIPE WorkSpace 临时 Docker 云环境与 LipeSpace 部署概念图"></figure>
      <div class="s-strip soft">云资源独立计量；免费本地功能不补贴无上限云成本。</div>
    </div>
    <div class="s-flow-steps">
      <div class="s-flow-step"><div class="s-num">01</div><div><h3>AI 打包 Docker 镜像</h3><p>将云应用上传到受限 WorkSpace，而非直接部署长期主机。</p></div></div>
      <div class="s-flow-step"><div class="s-num">02</div><div><h3>排队上云 + 性能限额</h3><p>按容量调度，限制 CPU / 内存 / 存储与网络滥用。</p></div></div>
      <div class="s-flow-step"><div class="s-num">03</div><div><h3>临时环境测试</h3><p>保留预览、日志和权限记录，让用户确认是否满足需求。</p></div></div>
      <div class="s-flow-step"><div class="s-num">04</div><div><h3>1 小时不用即释放实例</h3><p>释放 Docker 实例，降低闲置成本；数据保留策略需另行定义。</p></div></div>
      <div class="s-flow-step"><div class="s-num">05</div><div><h3>确认部署 → LipeSpace</h3><p>一键转入真正独享的月租虚拟主机，并清楚展示费用。</p></div></div>
    </div>
  </div>
</div>''', '汇报要点：WorkSpace 是低承诺验证层，LipeSpace 是长期部署层。来源/假设：1 小时闲置释放、性能限制与排队机制均为用户提出的规划参数，尚未经过真实负载与单位成本测试；图像为生成概念图。')

add(12, '战略五：Alien 全自动 AI 电脑管家', '11 / STRATEGY 5 · ALIEN', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">战略 5｜Master 规划，Alien 补齐实时操作的最后一公里</h2>
  <p class="slide-lead">Alien 负责真正需要像人一样操控电脑的地方；Master Agent 仍承担信息搜集、拆解与传统工具调用。</p>
  <div class="s-split right-wide">
    <div class="s-stack three">
      <div class="s-panel"><div class="s-label">MASTER AGENT</div><h3>任务规划与信息搜集</h3><p>拆解目标、调用传统工具、汇总结果，并按需派遣 Alien SubAgent。</p></div>
      <div class="s-panel"><div class="s-label">ALIEN SUBAGENT</div><h3>视觉定位与实时操控</h3><p>以 2.5D Visual SLAM 抽象桌面空间，面向游戏测试等实时场景验证。</p></div>
      <div class="s-panel"><div class="s-label">SELF-LEARNING</div><h3>“一个操作，越做越快”</h3><p>任务轨迹进入离线评估与微调候选；审核发布、人工接管和回滚必须先建立。</p></div>
    </div>
    <div class="s-visual-stack">
      <figure class="s-media cover"><img src="images/12-alien-spatial-agent.jpg" alt="Alien 通过 2.5D Visual SLAM 理解和操作桌面的研发概念图"></figure>
      <div class="s-strip">近期不计入收入承诺：先原型，后基准，再产品化。</div>
    </div>
  </div>
</div>''', '汇报要点：Alien 是高不确定性研发方向，不应与近期桌面和云收入绑定。图像：生成的研发概念图，非真实系统运行画面。Visual SLAM、自我微调与实时性均为用户设想，尚无成功率或延迟实测。', theme='theme-ink')

add(13, 'Alien 决策模型', '12 / ALIEN · DECISION MODEL', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">四层感知与决策，通过 Visual SLAM 共享桌面态势</h2>
  <p class="slide-lead">重绘用户提供的架构：反射层求快，短感知保持连续，长感知建模任务，运营感知沉淀经验。</p>
  <div class="s-visual-stack">
    <figure class="s-media no-border"><img src="images/13-alien-decision-model.png" alt="Alien 反射层、短感知层、决策性长感知层、运营性感知层与 2.5D Visual SLAM 的决策模型"></figure>
    <div class="s-strip soft">研发关口：端到端延迟 · 任务成功率 · 误操作率 · 人工接管 · 回滚有效性，均需基准验证。</div>
  </div>
</div>''', '汇报要点：此页严格按用户补充的决策模型重绘，并加入离线评估与回滚约束。来源：用户提供的 Alien 决策模型示意；YOLO V11、小 CNN + 轻量 RNN、Mamba、Episode Buffer 与 2.5D Visual SLAM 均为候选组件或研发假设，不代表现有实现。')

add(14, '商业模式与定价', '13 / BUSINESS MODEL', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">本地免费建立频次，订阅与云用量承接价值</h2>
  <p class="slide-lead">以下为建议测试结构，不是现行价格承诺；AI 调用与云计算 / 存储消耗应分开计量。</p>
  <div class="s-stack">
    <div class="s-price-grid">
      <div class="s-price"><h3>Free</h3><div class="price">¥0</div><p>基础本地编辑 / 查看<br>文件关联与插件入口<br>社区与基础同步</p><span class="tag">获客与高频入口</span></div>
      <div class="s-price recommended"><h3>Pro</h3><div class="price">¥22<small> / 月</small></div><p>个人 AI 权益<br>跨模块高级工作流<br>增强同步与任务历史</p><span class="tag">建议测试价</span></div>
      <div class="s-price"><h3>Pro+</h3><div class="price">¥49<small> / 月</small></div><p>更高 AI 额度<br>CLI 自动化增强<br>WorkSpace 配额 / 优先权益</p><span class="tag">建议测试价</span></div>
      <div class="s-price"><h3>Team</h3><div class="price">定制</div><p>团队席位与共享额度<br>权限、审计与支出限制<br>管理策略与服务支持</p><span class="tag">后续验证</span></div>
    </div>
    <div class="s-formula"><strong>收入结构</strong><span>个人订阅 + 团队席位 + AI 超额用量 + WorkSpace 资源用量 + LipeSpace 独享月租</span></div>
    <div class="s-strip soft">定价验证：支付意愿 · 每任务模型成本 · 云资源毛利 · 免费额度滥用 · 退款与续费</div>
  </div>
</div>''', '汇报要点：本地功能与资源消耗分层，避免订阅价格被不可控云成本吞噬。来源/假设：¥22 / ¥49 沿用项目既有商业方案，仅作为新一轮支付意愿测试起点；Team、WorkSpace 与 LipeSpace 价格需另行测算，未使用未经验证的市场规模或收入预测。')

add(15, '市场进入与增长指标', '14 / GO-TO-MARKET', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">从高频文件任务切入，用可分享成果带动增长</h2>
  <p class="slide-lead">滩头客群先聚焦个人开发者与技术创作者，再依据真实任务数据扩展，而非一开始覆盖所有办公人群。</p>
  <div class="s-split left-wide">
    <figure class="s-media no-border"><img src="images/15-growth-loop.png" alt="从文件关联安装到高频任务、成果分享与新用户导入的增长循环"></figure>
    <div class="s-stack four">
      <div class="s-panel soft"><div class="s-label">滩头场景</div><h3>一个文件，立即完成一个任务</h3><p>打开文本 / 文档 / 媒体，再调用 AI 或 CLI 完成下一步。</p></div>
      <div class="s-panel"><div class="s-label">获客动作</div><h3>插件、模板、CLI 示例与教程</h3><p>复用现有社区和教程入口，按场景制作可复用内容。</p></div>
      <div class="s-panel"><div class="s-label">北极星指标</div><h3>每周完成的跨模块任务数</h3><p>比下载量更接近工作流价值，且能连接本地与云端。</p></div>
      <div class="s-panel"><div class="s-label">四道验证</div><p>激活：首个任务完成　｜　留存：持续复访<br>付费：订阅转化　｜　云：测试到部署转化</p></div>
    </div>
  </div>
</div>''', '汇报要点：增长循环的每一环都必须来自真实任务价值，不用补贴制造虚假活跃。来源/假设：客群、渠道与指标均为后续验证框架；没有写入虚构用户量、转化率或收入目标。')

add(16, '发展阶段与资源关口', '15 / STAGE-GATE ROADMAP', '''<div class="slide-content s-layout" data-density="compact">
  <h2 class="slide-title title-sm">用阶段关口控制资源，不用未经验证的日期承诺</h2>
  <p class="slide-lead">每个阶段都必须留下可审查证据；未达到退出条件，不自动进入下一轮扩张。</p>
  <figure class="s-media no-border"><img src="images/16-stage-gates.png" alt="桌面根基、任务连接、云端接力与 Alien 研发的四阶段关口路线图"></figure>
</div>''', '汇报要点：路线图的核心是“何时停止或继续”，而不是给五项战略同时排期。来源/假设：四阶段与退出条件为规划建议；具体日期、人员和预算应在基准测试与需求验证后另立执行计划。')

add(17, '机遇与挑战', '16 / OPPORTUNITIES & RISKS', '''<div class="slide-content s-layout no-lead" data-density="dense">
  <h2 class="slide-title title-sm">机会真实存在，但每一个都附带可验证的前提</h2>
  <div class="s-stack">
    <div class="s-opportunities">
      <div class="s-opportunity">多格式入口<br><span class="s-accent">前提：跨模块复访成立</span></div>
      <div class="s-opportunity">本地到云的工作流<br><span class="s-accent">前提：部署转化与毛利成立</span></div>
      <div class="s-opportunity">实时桌面代理<br><span class="s-accent">前提：延迟、安全与成功率达标</span></div>
    </div>
    <div class="s-table-wrap"><table class="s-table">
      <colgroup><col style="width:18%"><col style="width:31%"><col style="width:51%"></colgroup>
      <thead><tr><th>挑战</th><th>触发信号</th><th>缓释动作</th></tr></thead>
      <tbody>
        <tr><td>范围失控</td><td>模块增加，但核心任务仍不稳定</td><td>冻结新品类；回到桌面基准、插件 API 与高频任务</td></tr>
        <tr><td>AI / CLI 同质化</td><td>用户只比较模型回答，不使用接续能力</td><td>强化文件上下文、diff 审查、模块与云任务状态</td></tr>
        <tr><td>云成本与滥用</td><td>闲置实例、异常网络或免费额度消耗上升</td><td>配额、队列、闲置释放、隔离、审计与独立计量</td></tr>
        <tr><td>Alien 技术风险</td><td>延迟、误操作或泛化失败无法收敛</td><td>独立研发预算；限定场景、人工接管、离线评估与回滚</td></tr>
        <tr><td>隐私与合规</td><td>文件、屏幕、模型数据或支付权限边界不清</td><td>最小化收集、显式授权、数据保留策略与内容 / 支付审查</td></tr>
      </tbody>
    </table></div>
    <div class="s-strip soft">管理原则：任何一个机会未通过前提验证，都不应反向推动更大范围扩张。</div>
  </div>
</div>''', '汇报要点：把风险写成可观察触发信号，才能形成真正的资源纪律。来源/假设：风险与缓释为规划建议；具体阈值需要在桌面性能测试、云成本模型、隐私评估和 Alien 原型中确定。')

# 18 Closing
slides.append('''<article class="deck-card">
  <section class="slide-frame theme-ink" aria-label="总结与待批准决策">
    <div class="page-badge">18/18</div>
    <div class="slide-stage">
      <div class="slide-kicker"><span>17 / SUMMARY &amp; DECISIONS</span><span>SLIPE · 2026</span></div>
      <div class="slide-content s-layout" data-density="compact" style="grid-template-rows:minmax(0,1fr) auto;">
        <div class="s-close">
          <div>
            <img class="s-close-logo" src="images/00-slipe-logo.jpg" alt="SLIPE 项目 Logo">
            <h2 class="s-close-title">先用桌面工作流赢得频次，<br>再用 AI 与云放大价值。</h2>
            <p class="s-close-sub">Alien 以研发里程碑赢得投入，而不是以愿景预支资源。</p>
          </div>
          <div class="s-stack three">
            <div class="s-panel"><div class="s-decision"><div class="s-num">01</div><div><h3>批准资源顺序</h3><p>桌面 → 模块 / CLI → 云 → Alien。</p></div></div></div>
            <div class="s-panel"><div class="s-decision"><div class="s-num">02</div><div><h3>批准商业边界</h3><p>本地低门槛；AI 与云独立计量；价格先测试。</p></div></div></div>
            <div class="s-panel"><div class="s-decision"><div class="s-num">03</div><div><h3>批准验证机制</h3><p>性能、留存、成本与安全未达关口，不扩张。</p></div></div></div>
          </div>
        </div>
        <div class="s-strip">会后行动：桌面基准清单 · 首批插件 API 范围 · 用户任务测试 · WorkSpace 成本与安全模型</div>
      </div>
    </div>
  </section>
  <details class="caption" open><summary>Slide notes</summary><p>汇报要点：本次需要形成三项决策，而不是只认可愿景。下一步先交付可执行的基准清单与验证计划，再据此确定日期、预算和人员配置。SLIPE Logo 来自工作区项目资产。</p></details>
</article>''')

assert len(slides) == TOTAL, len(slides)
html = TEMPLATE.read_text(encoding='utf-8')
html = html.replace('<html lang="en">', '<html lang="zh-CN">')
html = html.replace('<title>[TITLE]</title>', '<title>SLIPE 发展战略与商业模式规划</title>')
html = html.replace('  </style>', CSS + '\n  </style>', 1)
start_marker = '    <div class="waterfall" aria-label="Slide gallery">'
start = html.index(start_marker) + len(start_marker)
end = html.index('    </div>\n  </main>', start)
html = html[:start] + '\n      ' + '\n\n      '.join(slides) + '\n' + html[end:]
html = html.replace('</body>', '''<script>
    document.querySelectorAll('.caption a').forEach((link) => {
      link.addEventListener('click', (event) => event.stopPropagation());
    });
  </script>
</body>''')
OUT.write_text(html, encoding='utf-8')
print('Wrote', OUT, 'with', len(slides), 'slides')
