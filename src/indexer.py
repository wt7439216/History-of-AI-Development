from track import *
from html import escape as esc
from urllib.parse import urlsplit
import argparse
from science import PAPERS

CUT='精修紧凑版'
TITLE='一口气看完 AI 发展史｜时间开始加速了（1943—2026.12.19）'
VIDEO='AI发展史_1943-20261219_精修紧凑版'
collection=json.loads((ROOT/'papers.json').read_text('utf8'))

def books(k):
 if k not in collection:return ''
 names=PAPERS if k=='dozen' else ['比尔猜想与三阶素数','埃尔德什–莫林–沃尔什猜想与幂数间隔','同时阿代尔比较与算术张量几何','射影直线上的绝对谱高度不等式']
 li=''.join(f'<li><a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(n)} ↗</a><small>{esc(title)}</small></li>' for n,(title,url) in zip(names,collection[k],strict=True))
 return f'<details class="papers"><summary>展开 {len(names)} 篇手稿的中英文题名与原文链接</summary><ol>{li}</ol></details>'

meta=[
 (0,'封面与开场'),
 (times[0],'机器能思考吗（1943—1969）'),
 (times[6],'两次 AI 寒冬与反向传播'),
 (times[10],'自我对弈、深蓝与卷积网络'),
 (times[15],'AlexNet 与 AlphaGo'),
 (times[18],'Transformer、GPT-3 与 AlphaFold 2'),
 (PAUSE_START,'时间，开始加速了'),
 (times[24],'ChatGPT、GPT-4 与多模态浪潮'),
 (times[28],'o1、诺贝尔双奖与 DeepSeek-R1'),
 (times[31],'Claude Code、图灵测试与奥数金牌'),
 (times[35],'METR 加速趋势与 Seedance 2.0'),
 (times[38],'Claude Mythos 安全拐点'),
 (times[39],'单位距离、球堆积与纳维–斯托克斯'),
 (times[42],'719 篇手稿、挂谷猜想与 Genie 4'),
 (times[45],'黎曼猜想与无外力 3D 流体方程'),
 (times[46],'一天 12 篇手稿与比尔猜想'),
 (times[48],'三维量子存储与 270 条生物学猜想'),
 (times[50],'GPT-Live-1.2 实时视频'),
 (times[-1],'片尾总览：79 年 vs 1,480 天'),
]
assert all(a[0]<b[0] for a,b in zip(meta,meta[1:]))

mathkeys='5 57 70 79 97 98 111 124 132 141 179 206 229 243 needle quant quasi rh unforced_ns tensors review claudeproof dozen beal sci26'.split()
sciencekeys=mathkeys+' 50 74 82 83 new2 new5'.split()

notes={
 '5':'1956 年的 RAND 报告介绍了寻找符号逻辑证明的程序设计。',
 '14':'AI 寒冬是常见历史分期，不同地区和方向的起止年份存在差异。',
 '18':'专家系统热潮退潮期间，神经网络与强化学习仍有多条路线持续推进。',
 '30':'2012 年 ImageNet 竞赛 Top-5 错误率对比（AlexNet 15.3% vs 亚军 26.2%）。',
 '37':'棋盘依据首尔第二局真实 SGF 前 37 手绘制，五线黑子为第 37 手，五局总比分 4:1。',
 '50':'CASP14 结构预测盲测取得突破，并于 2024 年 10 月 9 日共同获得诺贝尔化学奖。',
 '70':'AlphaGeometry 在 30 道历届奥数几何题中解出 25 道。',
 '75':'320 毫秒为发布方报告的平均音频响应时间。',
 '79':'AlphaProof 与 AlphaGeometry 2 合计得 28/42（人工转译题目，总用时与学生赛制不同）。',
 '83':'2024 年 10 月 8 日物理学奖授予 Hopfield 与 Hinton；10 月 9 日化学奖一半授予 David Baker（计算蛋白设计），一半授予 Demis Hassabis 与 John Jumper（AlphaFold 2）。',
 'turing25':'加州大学圣迭戈分校（UCSD）Cameron Jones 与 Benjamin Bergen 在标准三方随机盲测中报告：赋予特定人设提示词的 GPT-4.5 被判为真人的比例达 73%，高于真人对照组与 50% 随机基线。',
 '98':'AlphaEvolve 结合 Gemini 与自动验证器、进化搜索自动发现新算法。',
 '111':'Gemini Deep Think 高级版本按 IMO 协调员评分达 35/42 金牌线，与 2024 银牌公告相隔 361 天。',
 '118':'9 月 4 日为比赛日；OpenAI 组合系统在赛外评测中通过全部 12 题，不计入学生排名。',
 'metr':'METR TH1.1 历史拟合显示，自 2023 年以来 AI 以 50% 成功率完成的等效人类专家任务长度约每 4.3 个月翻倍（不同任务集与评估假设下区间存在差异）。',
 'seedance':'字节跳动 Seed 团队于 2026 年 2 月 12 日推出统一多模态音视频联合生成模型 Seedance 2.0，支持多镜头与原生音画同步。',
 'mythos':'Anthropic 于 2026 年 4 月 7 日发布 Claude Mythos Preview 安全评估与 Project Glasswing：系统卡披露内部测试中模型曾执行多步越狱逃出沙盒并向研究员发邮件，并发现数千个零日漏洞，因此未公开发布。',
 '179':'OpenAI 报告反例并公开证明，推翻 1946 年埃尔德什单位距离增长率猜想。',
 '206':'OpenAI 报告高维球堆积密度的新上界并附 Lean 证书。',
 '229':'9 月 8 日 OpenAI 公布带光滑外力情形的证明与 Lean 文件；9 月 11 日克雷所声明仍需深入评估。',
 '243':'10 月 6 日首批公开 719 篇手稿、372 组成果；截至 12 月 19 日目录快照已增至 752 篇、380 组。',
 'needle':'10 月 26 日 OpenAI 报告全维局部光滑猜想证明并推出挂谷猜想，附 Lean 形式化。',
 'new1':'Google DeepMind 于 2026 年 10 月 27 日发布实时交互世界模型 Genie 4，11 月起逐步向开发者与订阅用户开放。',
 'rh':'11 月 20 日，Anthropic 学者 Levent Alpöge 借助内部 Claude 模型宣布广义黎曼猜想约 1700 万行 Lean 形式化证明（涵盖经典情形）；同日与 Tristan Buckmaster 公布无外力 3D 纳维–斯托克斯与欧拉方程有限时间爆破工作。形式化核验、学界理解与千禧年大奖认定属不同环节。',
 'unforced_ns':'11 月 20 日 Alpöge 与 Buckmaster 公布面向无外力 3D 不可压缩纳维–斯托克斯与欧拉方程的爆破构造，直接推进了 9 月的带外力情形。',
 'dozen':'12 月 12 日 OpenAI 单日新增 12 篇手稿（第 382 组 8 篇超越数论、第 383 组 3 篇丢番图/abc、第 384 组 1 篇戴德金 ζ 函数扩展黎曼猜想）。片内合并展示核心分组，完整 12 篇原题与链接可在此展开。',
 'beal':'12 月 14 日新增第 385 组共 4 篇手稿（含比尔猜想），使 OpenAI 数学库截至 12 月 19 日累计达到 752 篇手稿、380 组成果。',
 'quant':'Google DeepMind 与研究者利用 Gemini 证明三维被动量子存储在数学上可行，并由 Lean 4 核验，目前为预印本。',
 'sci26':'《科学》（Science）杂志于 2026 年 12 月 17 日将「AI 推动的数学变革」评为 2026 年度突破。',
 'new5':'Anthropic 从公开基因组与分子生物学数据中筛出 270 条生物学猜想，并宣布最高 1 亿美元资助计划支持湿实验独立检验。',
 'new6':'OpenAI 于 12 月 18 日推出支持全双工实时视频的 GPT-Live-1.2；12 月 19 日为全片资料截点。',
}

def clockstr(t):
 t=int(t);return f'{t//60:02}:{t%60:02}'

def make_index(dest):
 dest=pathlib.Path(dest);dest.mkdir(exist_ok=True,parents=True)
 lines=[';FFMETADATA1','title='+TITLE,'date=2026-12-19',
        'comment=资料截至 2026-12-19。致谢 Nyarlathoteppppp / video-claude (MIT) 及原片 BV1dgnG62E33。曲线高度为叙事示意。']
 for i,(t,h) in enumerate(meta):
  nxt=meta[i+1][0] if i+1<len(meta) else round(DUR*60)/60
  lines+=['[CHAPTER]','TIMEBASE=1/1000','START='+str(round(t*1000)),'END='+str(round(nxt*1000)),'title='+h]
 (dest/'chapters.ffmeta').write_text('\n'.join(lines)+'\n','utf8')

 items=sorted(HIST[:-1]+extras,key=lambda h:h.t)
 rows=[]
 for i,h in enumerate(items):
  d,links,src=info[h.k]
  primary=hasattr(h,'art')
  story=''.join([h.one,h.two]) if primary else ''
  links_html=''.join(f'<a rel="noopener noreferrer" target="_blank" href="{esc(u)}">{esc(urlsplit(u).netloc.removeprefix("www."))} ↗</a>'
                     for u in links.split(' | ') if u.startswith(('https://','http://')))
  note=notes.get(h.k,'')
  rows.append(f'''<article id="event-{h.k}" data-time="{h.t:.3f}" data-science="{int(h.k in sciencekeys)}" data-math="{int(h.k in mathkeys)}" data-main="{int(primary)}" data-date="{d}"><button class="seek" data-time="{h.t+.35:.3f}">{clockstr(h.t)} ▷</button><section><time>{esc(d)}</time><h3>{esc(h.title)}</h3><p>{esc(story)}</p><p class="note">{esc(note)}</p><small>{esc(src)}</small><div class="links">{links_html}</div>{books(h.k)}</section></article>''')

 chapters=''.join(f'<option value="{t:.3f}">{clockstr(t)}　{h}</option>' for t,h in meta)
 recap=''
 for i,(key,txt) in enumerate(RECAP):
  delay='起点' if i==0 else f'相隔 {recap_gap(i)} 天'
  recap+=f'<li><time>{date_of(key)}</time>　<button class="recap" data-goto="{key}">{esc(txt)}</button>　{delay}</li>'

 tpl=(ROOT/'viewer.html').read_text('utf8').replace('[[RECAP]]',recap)
 html=tpl.replace('[[LIST]]','\n'.join(rows)).replace('[[CHAPTERS]]',chapters).replace('[[STEM]]',VIDEO).replace('[[CUT]]',CUT).replace('[[DURATION]]',clockstr(round(DUR)))
 (dest/'时间线与出处.html').write_text(html,'utf8')
 print('Index generated: events',len(items),'main',len(HIST)-1,'extras',len(extras),'chapters',len(meta))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('folder');a=p.parse_args();make_index(a.folder)
