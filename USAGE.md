# AI每日动态使用指南

## 快速开始

### 1. 打开网页

直接在浏览器中打开 `index.html` 文件即可查看AI动态网页。

### 2. 查看内容

网页包含三个主要板块：

- **📋 政府/监管动态**：展示全球AI政策、法规和监管新闻
- **🚀 行业应用资讯**：追踪Google、Anthropic、Meta等顶级AI公司的产品动态
- **🎤 知名AI博主观点**：聚合数字生命卡兹克、张咋啦、傅盛、影视飓风等知名博主的最新观点

### 3. 更新数据

#### 方法一：手动更新

```bash
python3 update_ai_news.py
```

#### 方法二：自动更新

使用cron设置每日自动更新（以macOS/Linux为例）：

```bash
# 编辑crontab
crontab -e

# 添加以下行（每天早上8点执行）
0 8 * * * cd /Users/yijiazhu/WorkBuddy/20260312135416 && python3 update_ai_news.py
```

## 功能说明

### 网页功能

- **自动显示最新更新时间**：页面顶部显示最后更新时间
- **卡片式布局**：每个新闻条目以卡片形式展示，美观易读
- **响应式设计**：支持桌面和移动设备
- **刷新按钮**：点击页面底部的"刷新内容"按钮可以重新加载数据

### 自动化脚本功能

- **数据收集**：从网络搜集政府/监管新闻、行业资讯和博主内容
- **自动更新**：自动更新data.js文件，网页会自动显示最新数据
- **错误处理**：完善的错误处理和日志输出

## 文件说明

| 文件 | 说明 |
|------|------|
| `index.html` | 主页面文件，包含网页结构 |
| `styles.css` | 样式文件，定义网页外观 |
| `app.js` | 前端JavaScript，负责数据渲染和交互 |
| `data.js` | 数据文件，存储AI动态数据 |
| `update_ai_news.py` | Python自动化脚本，负责数据更新 |
| `web_scraper.py` | 网络抓取脚本（可选，使用Playwright） |
| `README.md` | 项目说明文档 |
| `USAGE.md` | 本使用指南 |

## 常见问题

### Q: 网页显示的内容是固定的吗？

A: 不是的。网页内容存储在 `data.js` 文件中，可以通过运行 `python3 update_ai_news.py` 来更新数据。设置自动化任务后，内容会每日自动更新。

### Q: 如何添加新的数据源？

A: 编辑 `update_ai_news.py` 文件，在相应的方法中添加新的关键词或API调用。

### Q: 网页可以在移动设备上使用吗？

A: 是的，网页采用了响应式设计，可以在手机、平板和桌面设备上正常显示。

### Q: 需要安装什么依赖吗？

A: 基础功能不需要安装任何依赖。如果需要使用网络抓取功能（`web_scraper.py`），需要安装Python依赖：

```bash
pip install playwright requests
playwright install
```

### Q: 如何自定义网页样式？

A: 编辑 `styles.css` 文件，可以修改颜色、布局、字体等样式属性。

### Q: 数据更新的频率可以调整吗？

A: 可以。修改cron任务的时间设置，或者在 `update_ai_news.py` 中添加调度逻辑。

### Q: 网页支持哪些浏览器？

A: 支持现代浏览器（Chrome、Firefox、Safari、Edge），不支持IE浏览器。

## 高级功能

### 集成真实API

要使用真实的网络搜索API，编辑 `update_ai_news.py` 文件：

1. 配置API密钥
2. 实现 `search_news()` 方法
3. 实现 `fetch_social_media()` 方法

### 使用Playwright抓取

`web_scraper.py` 文件提供了使用Playwright进行网页抓取的示例。要使用此功能：

1. 安装依赖：`pip install playwright && playwright install`
2. 运行脚本：`python3 web_scraper.py`

### 数据分析扩展

可以添加以下功能：
- 历史数据存储
- 趋势分析图表
- 关键词统计
- 情感分析

## 技术支持

如果遇到问题，请检查：

1. Python版本（需要3.7+）
2. 文件权限（确保脚本可以写入data.js）
3. 浏览器兼容性
4. 网络连接（如果使用网络抓取功能）

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue
- 发送邮件
- 项目维护者信息

---

祝您使用愉快！
