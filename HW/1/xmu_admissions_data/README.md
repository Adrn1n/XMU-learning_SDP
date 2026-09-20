# 102 课程作业：数据爬取 — 任务完成报告

## 任务概述
通过B站学习网络爬虫编写原理，利用大模型协助生成爬虫程序，爬取厦门大学招生网（https://zs.xmu.edu.cn/bks.htm）的网页材料，作为第二课RAG的附加知识库。

## 完成情况

### 1. 爬虫程序 (crawler.py)
位于 `/workspace/1/crawler.py`，功能包括：
- 使用 `requests` 获取网页内容
- 使用 `BeautifulSoup` + `lxml` 进行HTML解析
- 针对厦门大学招生网的页面结构定制了内容提取器
- 自动发现并爬取子链接
- 礼貌爬取（1秒间隔）

### 2. 爬取结果
- **共爬取 43 个页面**（23个预设页面 + 20个发现链接）
- 所有文件保存在 `/workspace/1/xmu_admissions_data/`

### 3. 输出文件结构
```
xmu_admissions_data/
├── index.json              # 汇总索引（含所有页面URL、标题、元数据）
├── rag_knowledge_base.txt  # RAG合并知识库文档
├── bks_主页.txt            # 本科生招生首页
├── bks_zsdt.txt            # 招生动态
├── bks_zszc.txt            # 招生政策
├── bks_zsjh.txt            # 招生计划
├── bks_wnlq.txt            # 往年录取
├── bks_tslzs.txt           # 特殊类招生
├── bks_tslzs_wylbss.txt    # 外语类保送生
├── bks_tslzs_gspydd.txt    # 高水平运动队
├── bks_tslzs_bslqydy.txt   # 保送录取运动员
├── bks_tslzs_qjjh.txt      # 强基计划
├── bks_tslzs_ysl.txt       # 艺术类
├── bks_tslzs_gxzxjh_fhjh_.txt  # 高校专项计划（凤凰计划）
├── bks_tslzs_ydxldz.txt    # 运动训练单招
├── bks_bkzsyxlxfs.txt      # 本科招生院系联系方式（详细联系表）
├── bks_bkzyjs.txt          # 本科专业介绍
├── zsxc.txt                # 魅力厦大
├── zsxc_mlsd_smxq.txt      # 思明校区
├── zsxc_mlsd_xaxq.txt      # 翔安校区
├── zsxc_mlsd_zzxq.txt      # 漳州校区
├── zsxc_mlsd_mlxyfx.txt    # 马来西亚分校
├── zsxc_xszbap.txt         # 线上直播安排
├── zsxc_xxxjxc.txt         # 线下宣讲行程
├── zsxc_lxfs.txt           # 联系方式
└── ...（17个额外发现页面）
```

### 4. 数据质量
- 导航栏、页脚等非内容文本已过滤
- 每个页面包含：URL、标题、爬取时间、纯文本内容
- RAG知识库已合并为单一文档，格式为Markdown

### 5. 关键数据亮点
- **招生政策页**：包含2026年招生章程、专业大类设置方案、体检要求等
- **强基计划页**：包含完整的强基计划公告系列（5份）+ 4个专业培养方案
- **院系联系方式**：详细的学院/系联系方式表（电话、邮箱、联系人）
- **招生动态**：最新的招生宣讲、录取公示等信息
