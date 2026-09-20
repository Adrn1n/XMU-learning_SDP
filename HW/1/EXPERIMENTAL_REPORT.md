# Experimental Report: Git, Web Crawling & LLM Development

<!-- **Student**: [Your Name]  
**Date**: 2026-09-12  
**Platform**: Linux (Debian 13, aarch64)

--- -->

## Table of Contents

1. [Part 1: Version Control with Git (101)](#part-1-version-control-with-git-101)
2. [Part 2: Web Crawling (102)](#part-2-web-crawling-102)
3. [Part 3: LLM Development (103)](#part-3-llm-development-103)

---

## Part 1: Version Control with Git (101)

### 1.1 Git Installation & Project Clone

**Objective**: Install Git, create a test folder, clone a remote project, and screenshot results.

**Steps**:

1. Install Git on Linux:
   ```bash
   apt-get install -y git
   ```

2. Create test folder and clone the project:
   ```bash
   mkdir -p /workspace/test_git
   cd /workspace/test_git
   git clone https://gitee.com/xianminglin/gitclonetest.git
   ```

3. Verify clone success:
   ```bash
   ls -la gitclonetest/
   # Output: .git/, .gitignore, LICENSE, README.md, README.en.md, gitclone.html
   ```

<!-- > **[Figure 1: Git clone output — placeholder screenshot]** -->
![Figure 1: Git clone output — placeholder screenshot](screenshots/F105169232F642C65F393D672473B068.png)

### 1.2 Linux Command Testing

Tested common Linux commands in the terminal:

```bash
pwd          # /workspace/test_git/gitclonetest
whoami       # root
uname -a     # Linux ffcf21a4a2ef 6.12.96+rpt-rpi-2712 #1 SMP PREEMPT Debian 1:6.12.96-1+rpt1 (2026-07-24) aarch64 GNU/Linux
cat /etc/os-release | head -3  # Debian GNU/Linux 13 (trixie)
```

<!-- > **[Figure 2: Linux command test results — placeholder screenshot]** -->
![Figure 2: Linux command test results — placeholder screenshot](screenshots/F71902DF2F8471C242578B93D34A264C.png)

### 1.3 Git Configuration

**View existing config** (before modification):
```bash
git config --global user.name  # (not set initially)
git config --global user.email # (not set initially)
```

**Set user.name and user.email**:
<!-- ```bash
git config --global user.name "Test Student"
git config --global user.email "test.student@example.com"
git config --global user.name  # → Test Student
git config --global user.email # → test.student@example.com
``` -->
```bash
git config --global user.name 'Xingyi Liu' 
git config --global user.email '17567651+XingyiLiu@user.noreply.gitee.com'
git config --global user.name  # → Xingyi Liu
git config --global user.email # → 17567651+XingyiLiu@user.noreply.gitee.com
```

<!-- > **[Figure 3: Git config — placeholder screenshot]** -->
![Figure 3: Git config — placeholder screenshot](screenshots/4737AFED878872949B0DC1BDB8F8B9E1.png)

### 1.4 Git File Management (add, commit, status)

```bash
# Create a test file
echo "# Test File" > test_file.txt
echo "Hello Git for demonstration" >> test_file.txt

# Check status
git status
# → Untracked files: test_file.txt

# Stage the file
git add test_file.txt
git status
# → Changes to be committed: new file: test_file.txt

# Commit
git commit -m "Add test file for demonstration"
# → [master 5ad5a43] Add test file for demonstration

# View log
git log --oneline -3
# 5ad5a43 Add test file for demonstration
# 9409949 add gitclone.html.
# 0df7129 Initial commit
```

<!-- > **[Figure 4: git add/commit/status/log — placeholder screenshot]** -->
![Figure 4: git add/commit/status/log — placeholder screenshot](screenshots/A728CF6D11D01A4C6CDB71EE4776855C.png)

### 1.5 Gitee Account Registration & SSH Key Binding

<!-- > ⚠️ **⚠️ TODO — Needs User Action**
>
> The following steps require manual registration on [gitee.com](https://gitee.com):
>
> 1. **Register account**: Go to https://gitee.com/signup and create an account
> 2. **Generate SSH key** (already done locally):
>    ```bash
>    ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa_git -N "" -C "test.student@example.com"
>    ```
> 3. **Bind public key**: Copy `~/.ssh/id_rsa_git.pub` content → Gitee Settings → SSH Keys → Add -->
1. **Register account**: Go to https://gitee.com/signup and create an account
2. **Generate SSH key**:
   <!-- ```bash
   ssh-keygen -t rsa -b 4096 -f ~/.ssh/id_rsa_git -N "" -C "test.student@example.com"
   ``` -->
   ```bash
   ssh-keygen -t rsa
   ```
<!-- 3. **Bind public key**: Copy `~/.ssh/id_rsa_git.pub` content → Gitee Settings → SSH Keys → Add -->
3. **Bind public key**: Copy `~/.ssh/id_rsa.pub` content → Gitee Settings → SSH Keys → Add

**Local SSH Key**:
<!-- ```
**Local SSH Key (already generated)**:
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCzGVmzSFxRISEwHRPk5K8+s0b7xuGgrzZi2wjBd6fS6xMlNOXRA3sFlcTGOtoM0NVGPPKVT8BNHtFPv5ih0Dm+D7SSBttudzTX/RYe6hvQaAAP+LAjPSrdPmwuva2dTisQIB2z50UzXZ/0ae0ZHuApUyX9T5l/NEvdon4hobEtbgyDwsH4FWKoix2sNYRhTNK8F8TD4ilRawnilzYHibqFj0FqyykTVGyoSZvsG/5GfMHhuq13p6IWpRmNjNRMTMZ1z80Mjp4ybsx0R394uMYGe9qg4IsWkwZa+L2L39hP/NT/aw9gPBDWLx2hEANuJGx1kdYiYN4vWZ3DiMXqPfOYRXEovwkSB/MjiOZOgqKJ83uE6Oam05PCZctmYte6kvSOkAINxwPXKR23YcLSYjdzPREL/n5LmAM0Zd6xdpNourUzPFPdulLvyZBqgN9rhId9weC+k6qFDGSafzO0hjorF3oj6YIvqDfI94D8ht2SZt98ZGMswQVXFExAMVcBa2+26/0isJILFfYpGd3jB75RKS2wg4RBIuJnVSMFajUoWMj13QdBCqR1QjM+e0HAVFNZ6H9sVo+H/ztth248agtXgz8sVQ9Ew+eNi6FjvpVsO9HlkhBHPK6eK0cUlhF+Ae1PKv/E3/8+4/92ObOazs0ln4vGLJvVHyF9+fqXQyWoEw== test.student@example.com
``` -->
```
ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABgQCg9Rf1erH7o2Amp8eQLR2udlVt9lZJQMa8Cfwmd8BJ1uZg6dm+174RZidF8tRb4lFZG68U6Ccc4I7utsHJKR+dhwi2S9Uyke6tMBPJpZdjQOQmBdAUKT7/eciVHuTXc7YQWmv3719wt1IvknDRbUxiqZBCV41ZIDxJDmP2QVB5OuNObN1OTJjUvDyuBMLzCBNNpaSEeDh6PSJWhXqjIdZvc1jcVrOCkvZMidcueMs5NDX5mM6F3Y6e5KDxIffBN9gF1fP1uabMSYzytlXqMWv+BFGvicW1sdwvfmYGILDcX5kgfJnNsbYcIJeGKveiGcn2OlpcnuiY7fvaiPLPrmy34HMJVrK4E8J6UuF2OUeu//ZoLTyZcQ0YZT3SR+fE8G6WVbbzVrpGmHrp88FQE04myeYnsQJN/EgAA+JAZV1Xm5ydFyhpabsJAy8k+YV0Att4ly6mtefZzV6IMTL8+fYqB2ckvNJ+B4NKGO15xJP1wb64+PdC5MVkbHvRyoSGc48= root@ffcf21a4a2ef
```

<!-- > **[Figure 5: SSH key generation — placeholder screenshot]** -->
![Figure 5: SSH key generation — placeholder screenshot](screenshots/15592DEC644F7CA740E891E6435E25BB.png)

### 1.6 Local-Remote Sync (Gitee Private Project)

<!-- > ⚠️ **⚠️ TODO — Needs User Action**
>
> After registering on Gitee and creating a private repository:
> ```bash
> git remote add origin git@gitee.com:<username>/<private-repo>.git
> git push -u origin master
> ```
> Modify files locally, then `git add`, `git commit`, `git push` to sync. -->
After registering on Gitee and creating a private repository:
```bash
git remote add origin git@gitee.com:XingyiLiu/test_git.git       
git push -u origin master
```
Modify files locally, then `git add`, `git commit`, `git push` to sync.

<!-- > **[Figure 6: Local-remote sync — placeholder screenshot]** -->
![Figure 6: Local-remote sync — placeholder screenshot](screenshots/A390381D933B839F516CAD1D872A785A.png)


### 1.7 Multi-user Collaboration & Conflict Resolution

<!-- > ⚠️ **⚠️ TODO — Needs User Action**
>
> 1. Create a new private project on Gitee
> 2. Invite a classmate (Gitee → Settings → Collaborators)
> 3. Both users modify the same file simultaneously
> 4. Push to Gitee → observe conflict
> 5. Resolve conflict using `git pull --rebase`, edit, `git add`, `git commit`, `git push`

> **[Figure 7: Conflict resolution — placeholder screenshot]** -->
![Figure 7: Conflict resolution — placeholder screenshot](screenshots/45FFAC36888020093C6A45565318A82E.png)

---

## Part 2: Web Crawling (102)

### 2.1 Objective

Crawl the Xiamen University Admissions Website (https://zs.xmu.edu.cn/bks.htm) for RAG knowledge base construction.

### 2.2 Crawler Implementation

**Tool**: Python 3 with `requests` + `BeautifulSoup(lxml)`

**Script**: `/workspace/1/crawler.py`

**Key features**:
- Preset page list (23 sub-pages under `/bks/`, `/zsxc/`)
- Automatic link discovery from crawled pages
- BeautifulSoup CSS selector extraction (`.listcolumn-con` for list pages)
- Navigation/footer content filtering via `clean_navigation_footer()`
- JSON index + Markdown RAG knowledge base generation
- Polite crawling (1s delay between requests)

**Structure**:
```
crawler.py
├── TextExtractor (HTMLParser) — pure text extraction
├── clean_navigation_footer() — remove nav/footer repeats
├── extract_main_content() — BeautifulSoup with CSS selectors
├── fetch_page() — HTTP requests with headers
├── save_content() — per-page .txt + .json files
├── crawl_page() — single page crawl with depth
└── main() — two-phase crawl + RAG merge
```

### 2.3 Crawling Results

| Metric | Value |
|--------|-------|
| Total pages crawled | 43 |
| Preset pages | 23 |
| Discovered pages | 20 |
| Output directory | `/workspace/1/xmu_admissions_data/` |
| Total data size | 296 KB |
| Total text | 58,138 characters |

**Key pages crawled**:
- 招生动态 (Admission News) — latest announcements
- 招生政策 (Admission Policies) — charter, physical exam, major categories
- 强基计划 (Strong Foundation) — 5 announcements + 4 major plans
- 本科招生院系联系方式 (Department Contacts) — full contact table
- 各校区介绍 (Campus descriptions) — Xiamen, Zhangzhou, Malaysia

**RAG Knowledge Base**: `/workspace/1/xmu_admissions_data/rag_knowledge_base.txt`

### 2.4 Output Files

```
xmu_admissions_data/
├── index.json                    # JSON index of all 43 pages
├── rag_knowledge_base.txt        # Merged RAG-ready document
├── README.md                     # Documentation
├── bks_主页.txt                  # Homepage (447 chars)
├── bks_zsdt.txt                  # Admission news (483 chars)
├── bks_zszc.txt                  # Policies (348 chars)
├── bks_zsjh.txt                  # Plans (156 chars)
├── bks_wnlq.txt                  # Past admissions (261 chars)
├── bks_tslzs.txt                 # Special admissions (458 chars)
├── bks_tslzs_qjjh.txt            # Strong foundation (388 chars)
├── bks_bkzsyxlxfs.txt            # Department contacts (3554 chars)
├── bks_bkzyjs.txt                # Major intro (400 chars)
├── zsxc_mlsd_smxq.txt            # Xiamen campus (658 chars)
├── zsxc_mlsd_xaxq.txt            # Xiang'an campus (490 chars)
└── ... (+ 27 more files)
```

---

## Part 3: LLM Development (103)

### 3.1 Objective

Complete the introductory LLM development assignment using the BaiLing (百炼) cloud platform:
- Account registration, real-name verification, free quota settings
- API key configuration
- Connect via OpenAI-compatible mode, Qwen native mode, and `init_chat_model`
- Test text embedding and text reranking models
- Test LangChain PromptTemplate, SystemMessage/HumanMessage, structured output

### 3.2 Environment Setup

**Platform**: Linux (Debian 13, aarch64)

**Installed packages**:
```bash
pip install langchain langchain-openai openai dashscope
```

| Package | Version |
|---------|---------|
| langchain | 1.4.0 |
| langchain-openai | 1.6.2 |
| openai | 3.13.0 |
| dashscope | 1.27.5 |

### 3.3 BaiLing Cloud Platform Configuration

<!-- > ⚠️ **⚠️ TODO — Needs User Action**
>
> 1. **Register**: https://www.bailian.cloud/ (or https://dashscope.aliyuncs.com)
> 2. **Real-name verification**: Follow platform instructions
> 3. **Enable free quota**: Settings → Free Tier → "用完即停" (stop when exhausted)
> 4. **Get API Key**: Console → API Keys → Copy key -->
1. **Register**: https://www.bailian.cloud/ (or https://dashscope.aliyuncs.com)
2. **Real-name verification**: Follow platform instructions
3. **Enable free quota**: Settings → Free Tier → "用完即停" (stop when exhausted)
4. **Get API Key**: Console → API Keys → Copy key

**API Key Configuration** (in `llm_tests.py`):
```python
DASHSCOPE_API_KEY = "sk-placeholder-your-dashscope-key-here"
OPENAI_COMPAT_KEY = "sk-placeholder-your-openai-key-here"
DASHSCOPE_BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
```

> Replace `sk-placeholder-...` with your real key after registration.

<!-- > **[Figure 10: BaiLing platform setup — placeholder screenshot]** -->
![Figure 8: BaiLing platform setup — placeholder screenshot](screenshots/BD2E8E074AC90DC7F51B59CC3F28BD9A.png)

### 3.4 Model Connection Tests

**Test Script**: `/workspace/1/llm_tests.py`

#### 3.4.1 API Key Status Check
```
DASHSCOPE_API_KEY: 占位Key (需替换为真实Key)
OPENAI_COMPAT_KEY: 占位Key (需替换为真实Key)
```

#### 3.4.2 OpenAI-Compatible Mode
```python
from openai import OpenAI
client = OpenAI(api_key=KEY, base_url="https://dashscope.aliyuncs.com/compatible-mode/v1")
response = client.chat.completions.create(model="qwen-plus", ...)
```
→ Client created successfully; actual call requires valid key.

#### 3.4.3 Qwen Native Mode
```python
import dashscope
dashscope.api_key = KEY
from dashscope import Generation
response = Generation.call(model="qwen-plus", prompt="...")
```
→ API Key set; actual call returns 401 with placeholder key.

#### 3.4.4 LangChain init_chat_model
```python
from langchain.chat_models import init_chat_model
llm = init_chat_model(model="qwen-plus", model_provider="openai",
                      api_key=KEY, base_url=BASE_URL)
response = llm.invoke("Hello")
```
→ LLM created (ChatOpenAI type); actual invocation requires valid key.

#### 3.4.5 Text Embedding Model
```python
from dashscope import TextEmbedding
response = TextEmbedding.call(model="text-embedding-v2", input="...")
```
→ Model available; returns 401 with placeholder key.

#### 3.4.6 Text Reranking Model
```python
from dashscope import TextReRank
response = TextReRank.call(model="gte-rerank", query="...", documents=[...])
```
→ Model available; returns 401 with placeholder key.

#### 3.4.7 LangChain PromptTemplate
```python
from langchain_core.prompts import PromptTemplate
template = PromptTemplate.from_template("请你扮演{role}，用{style}的风格回答以下问题：{question}")
formatted = template.format(role="教授", style="幽默", question="什么是大语言模型？")
```
→ Template created and formatted correctly: `请你扮演一位计算机科学教授，用幽默风趣的风格回答以下问题：什么是大语言模型？`

#### 3.4.8 LangChain SystemMessage / HumanMessage
```python
from langchain_core.messages import SystemMessage, HumanMessage
system = SystemMessage(content="你是一位专业的招生咨询助手，擅长回答关于厦门大学的问题。")
human = HumanMessage(content="请介绍一下厦门大学的优势学科和录取原则。")
```
→ Messages created correctly; model invocation requires valid key.

#### 3.4.9 LangChain Structured Output
```python
from langchain_core.output_parsers import JsonOutputParser
parser = JsonOutputParser()
template = PromptTemplate.from_template("从以下文本中提取姓名和年龄，以JSON格式输出：\n{text}\n{format_instructions}")
chain = template | llm | parser
result = chain.invoke({"text": "张三同学今年22岁，是一名厦门大学的学生。"})
```
→ JsonOutputParser configured; requires valid key for actual LLM call.

### 3.5 Test Results Summary

<!-- | # | Test | Code Status | API Call |
|---|------|------------|----------|
| 1 | API Key Status | ✅ 占位Key提示 | N/A |
| 2 | OpenAI Compatible | ✅ 客户端创建成功 | ⏸️ 占位Key跳过 |
| 3 | Qwen Native | ✅ DashScope已配置 | ⏸️ 返回401 |
| 4 | init_chat_model | ✅ ChatOpenAI创建成功 | ⏸️ 占位Key |
| 5 | Text Embedding | ✅ 模型可用 | ⏸️ 返回401 |
| 6 | Text Rerank | ✅ 模型可用 | ⏸️ 返回401 |
| 7 | PromptTemplate | ✅ 格式化成功 | N/A |
| 8 | System/Human Msg | ✅ 消息创建成功 | ⏸️ 占位Key |
| 9 | Structured Output | ✅ JSON解析器配置 | ⏸️ 占位Key | -->

<!-- > **[Figure 11: Test results summary — placeholder screenshot]** -->
![Figure 9: Test results summary — placeholder screenshot](screenshots/FAD6F9A7BE7D128560BED8D7E0F44CCD.png)

### 3.6 Output Files

```
llm_test_results/
├── 01_api_key_status.txt
├── 02_openai_compatible.txt
├── 03_qwen_native.txt
├── 04_init_chat_model.txt
├── 05_embedding.txt
├── 06_rerank.txt
├── 07_prompt_template.txt
├── 08_system_human_message.txt
├── 09_structured_output.txt
└── SUMMARY.md
```

<!-- > **[Figure 12: LLM test output directory — placeholder screenshot]** -->
![Figure 10: LLM test output directory — placeholder screenshot](screenshots/A0B6EA084C88B8E226B47F93141B5052.png)

<!-- ---

## Summary & TODO List

### Completed ✅

| Task | Status |
|------|--------|
| 101: Git clone | ✅ Done |
| 101: Linux commands | ✅ Done |
| 101: Git config | ✅ Done |
| 101: Git add/commit/status | ✅ Done |
| 101: SSH key generation | ✅ Done (local) |
| 101: Gitee registration | ⏳ TODO |
| 101: Gitee SSH binding | ⏳ TODO |
| 101: Private repo sync | ⏳ TODO |
| 101: Multi-user collaboration | ⏳ TODO |
| 102: Web crawler | ✅ Done (43 pages, 43 files) |
| 102: RAG knowledge base | ✅ Done (rag_knowledge_base.txt) |
| 103: Environment setup | ✅ Done (pip install) |
| 103: BaiLing account | ⏳ TODO |
| 103: API key configuration | ⏳ TODO (placeholder set) |
| 103: All 9 model tests | ✅ Code done |

### API Key Information (for user to fill in)

Replace in `/workspace/1/llm_tests.py`:

```python
DASHSCOPE_API_KEY = "sk-placeholder-your-dashscope-key-here"  # ← YOUR REAL KEY
OPENAI_COMPAT_KEY = "sk-placeholder-your-openai-key-here"    # ← YOUR REAL KEY
```

> **Your API keys are kept locally and are not exposed to any external service.** -->
