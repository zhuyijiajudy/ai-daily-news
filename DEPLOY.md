# 网页部署指南

本指南将帮助您将AI每日动态网页部署到云端，让团队成员都能访问。

## 方案选择

根据您的需求，推荐以下几种部署方案：

### 方案1：GitHub Pages（推荐，免费且简单）

**优点**：
- 完全免费
- 配置简单，几分钟完成
- 支持自定义域名
- 自动HTTPS

**部署步骤**：

1. **创建GitHub仓库**
   ```bash
   # 初始化git仓库
   cd /Users/yijiazhu/WorkBuddy/20260312135416
   git init
   git add .
   git commit -m "Initial commit: AI Daily News"
   ```

2. **在GitHub上创建新仓库**
   - 访问 https://github.com/new
   - 仓库名：`ai-daily-news`（或其他您喜欢的名称）
   - 设置为Public
   - 不要勾选任何初始化选项
   - 点击"Create repository"

3. **推送代码到GitHub**
   ```bash
   # 添加远程仓库（替换YOUR_USERNAME为您的GitHub用户名）
   git remote add origin https://github.com/YOUR_USERNAME/ai-daily-news.git

   # 推送代码
   git push -u origin main
   ```

4. **启用GitHub Pages**
   - 进入仓库页面
   - 点击"Settings" → "Pages"
   - 在"Source"中选择"Deploy from a branch"
   - 选择"main"分支和"/ (root)"目录
   - 点击"Save"

5. **访问您的网页**
   - 等待1-2分钟
   - 访问：`https://YOUR_USERNAME.github.io/ai-daily-news/`

### 方案2：Vercel（推荐，速度快）

**优点**：
- 完全免费
- 全球CDN加速
- 自动部署
- 支持自定义域名
- 性能优异

**部署步骤**：

1. **准备代码仓库**
   - 按照方案1的步骤创建GitHub仓库并推送代码

2. **连接Vercel**
   - 访问 https://vercel.com
   - 使用GitHub账号登录
   - 点击"New Project"
   - 选择您的`ai-daily-news`仓库
   - 点击"Deploy"

3. **访问您的网页**
   - 部署完成后，Vercel会提供访问链接
   - 格式：`https://ai-daily-news.vercel.app`

### 方案3：Netlify（推荐，功能丰富）

**优点**：
- 完全免费
- 拖拽部署
- 自动HTTPS
- 支持表单处理

**部署步骤**：

1. **准备代码**
   - 将整个文件夹压缩为zip文件

2. **部署到Netlify**
   - 访问 https://netlify.com
   - 注册账号
   - 登录后，将压缩包拖到部署区域
   - 等待部署完成

3. **访问您的网页**
   - Netlify会提供一个随机URL
   - 可以在设置中自定义域名

### 方案4：腾讯云云开发（Tencent CloudBase）

**优点**：
- 国内访问速度快
- 完全免费额度
- 支持后端服务
- 适合中文用户

**部署步骤**：

1. **安装CloudBase CLI**
   ```bash
   npm install -g @cloudbase/cli
   ```

2. **登录CloudBase**
   ```bash
   tcb login
   ```

3. **初始化项目**
   ```bash
   cd /Users/yijiazhu/WorkBuddy/20260312135416
   tcb init
   ```

4. **部署**
   ```bash
   tcb hosting deploy
   ```

5. **访问您的网页**
   - CloudBase会提供一个访问链接

## 推荐方案：GitHub Pages + Vercel

我建议使用**GitHub Pages**或**Vercel**，因为：
- 完全免费
- 部署极其简单
- 性能优异
- 支持自动更新

## 更新自动化部署

如果您希望自动化脚本也能自动更新网页，可以：

### 方法1：手动更新

1. 运行更新脚本
   ```bash
   python3 update_ai_news.py
   ```

2. 提交并推送更新
   ```bash
   git add data.js
   git commit -m "Update AI news data"
   git push
   ```

3. GitHub Pages/Vercel会自动重新部署

### 方法2：自动化脚本（可选）

创建一个自动化脚本，将数据更新和推送合并：

```bash
#!/bin/bash
# auto-update.sh

# 更新数据
python3 update_ai_news.py

# 提交并推送
git add data.js
git commit -m "Auto-update: AI news data"
git push
```

设置定时任务：
```bash
crontab -e

# 添加每日自动更新和部署
0 8 * * * cd /Users/yijiazhu/WorkBuddy/20260312135416 && ./auto-update.sh
```

## 团队分享

部署成功后，您可以：

1. **分享链接**：将网页URL发送给团队成员
2. **添加书签**：让团队成员添加到浏览器书签
3. **定期访问**：团队成员可以每天查看最新AI动态

## 域名自定义（可选）

如果您想使用自定义域名：

1. **购买域名**：在阿里云、腾讯云等平台购买
2. **配置DNS**：将域名指向部署平台
3. **在部署平台设置**：在设置中添加自定义域名

## 成本说明

- **GitHub Pages**：完全免费
- **Vercel**：个人使用免费
- **Netlify**：个人使用免费
- **CloudBase**：每月免费额度足够使用

## 安全注意事项

1. **公开访问**：这些方案都是公开的，任何人都可以访问
2. **隐私保护**：不要在代码中包含敏感信息（如API密钥）
3. **访问控制**：如果需要限制访问，考虑添加密码保护

## 问题排查

### 网页无法访问
- 检查DNS解析是否生效
- 等待几分钟让CDN缓存更新
- 查看部署日志

### 样式错乱
- 检查文件路径是否正确
- 确保所有文件都已上传
- 清除浏览器缓存

### 数据未更新
- 检查data.js是否正确更新
- 确认git推送成功
- 等待CDN缓存刷新

## 推荐方案总结

| 方案 | 难度 | 速度 | 成本 | 推荐指数 |
|------|------|------|------|----------|
| GitHub Pages | ⭐⭐ | ⭐⭐⭐ | 免费 | ⭐⭐⭐⭐⭐ |
| Vercel | ⭐ | ⭐⭐⭐⭐⭐ | 免费 | ⭐⭐⭐⭐⭐ |
| Netlify | ⭐ | ⭐⭐⭐⭐ | 免费 | ⭐⭐⭐⭐ |
| CloudBase | ⭐⭐⭐ | ⭐⭐⭐⭐ | 免费 | ⭐⭐⭐ |

---

**建议**：首次部署推荐使用**Vercel**，步骤最简单，速度最快。
