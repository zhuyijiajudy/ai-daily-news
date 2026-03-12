# AI每日动态更新工具

一个每日自动更新的AI动态追踪网页，从互联网搜集最新的AI相关资讯。

## 功能特点

- **三个核心板块**：
  1. 📋 **政府/监管动态** - 收集全球AI政策、法规和监管新闻
  2. 🚀 **行业应用资讯** - 追踪Google、Anthropic、Meta等顶级AI公司的产品动态
  3. 🎤 **知名AI博主观点** - 聚合数字生命卡兹克、张咋啦、傅盛、影视飓风等知名博主的最新观点

- **自动更新机制**：支持每日自动更新，保持内容新鲜度
- **现代化界面**：采用渐变设计、卡片式布局和响应式设计
- **多平台支持**：整合微博、小红书、X(Twitter)等社交平台内容

## 项目结构

```
AI每日动态/
├── index.html           # 主页面文件
├── styles.css           # 样式文件
├── data.js              # 数据文件（存储AI动态数据）
├── app.js               # 主应用逻辑
├── update_ai_news.py    # Python自动更新脚本
├── web_scraper.py       # 网络抓取脚本（使用Playwright）
└── README.md            # 项目说明文档
```

## 快速开始

### 1. 打开网页

直接在浏览器中打开 `index.html` 文件即可查看AI动态网页。

### 2. 手动更新数据

#### 方法一：使用基础脚本（模拟数据）
```bash
python3 update_ai_news.py
```

#### 方法二：使用网络抓取（需要安装依赖）
```bash
# 安装依赖
pip install playwright requests

# 安装Playwright浏览器
playwright install

# 运行网络抓取
python3 web_scraper.py
```

### 3. 自动更新设置

#### 使用 cron（Linux/macOS）
```bash
# 编辑crontab
crontab -e

# 添加每日早上8点自动更新
0 8 * * * cd /path/to/项目目录 && python3 update_ai_news.py
```

#### 使用任务计划程序（Windows）
1. 打开"任务计划程序"
2. 创建基本任务
3. 设置触发器为"每日"
4. 设置操作为运行 `python3 update_ai_news.py`

## 技术栈

### 前端
- **HTML5** - 页面结构
- **CSS3** - 样式设计，使用渐变和动画效果
- **JavaScript (ES6+)** - 交互逻辑和数据渲染

### 后端/自动化
- **Python 3.7+** - 自动化脚本
- **Playwright** - 网页抓取和浏览器自动化
- **Requests** - HTTP请求库

## 数据来源说明

### 政府/监管新闻
- 欧盟委员会 AI法案页面
- 中国国家发改委 AI政策
- 美国参议院听证会信息
- 其他各国AI监管机构官方发布

### 行业应用资讯
- Google AI Blog
- Anthropic Research
- Meta AI 官方公告
- Microsoft AI 博客
- OpenAI 研究更新

### 知名AI博主
- **数字生命卡兹克** - 微博/X (Twitter)
- **张咋啦** - 小红书
- **傅盛** - 微博
- **影视飓风** - 小红书

## 自定义配置

### 修改更新频率

编辑 `update_ai_news.py` 中的定时任务设置，或修改crontab配置。

### 添加新的数据源

1. **政府/监管新闻**：在 `update_ai_news.py` 的 `collect_government_news()` 方法中添加新的搜索关键词
2. **行业资讯**：在 `collect_industry_news()` 方法中添加新的公司名称
3. **博主内容**：在 `collect_blogger_content()` 方法中添加新的博主信息

### 修改样式

编辑 `styles.css` 文件，自定义颜色、布局和动画效果。

## 注意事项

1. **网络抓取限制**：
   - 部分网站有反爬虫机制，需要谨慎使用
   - 建议使用官方API代替直接抓取
   - 遵守各平台的robots.txt规则

2. **数据更新**：
   - 确保Python脚本有足够的权限写入 `data.js` 文件
   - 定期检查更新日志，确保脚本正常运行

3. **浏览器兼容性**：
   - 网页支持现代浏览器（Chrome、Firefox、Safari、Edge）
   - 不支持IE浏览器

## 未来计划

- [ ] 集成更多数据源和API
- [ ] 添加数据分析和趋势图表
- [ ] 支持多语言切换
- [ ] 添加用户订阅功能
- [ ] 实现移动端App版本

## 许可证

MIT License

## 联系方式

如有问题或建议，请通过以下方式联系：
- 提交Issue
- 发送邮件
- 项目维护者信息

---

**最后更新**: 2026年3月12日
