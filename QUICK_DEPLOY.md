# 快速部署指南 - 5分钟让团队成员访问您的AI新闻网页

## 🚀 最简单的方法：使用Vercel（推荐）

### 第1步：创建GitHub仓库（2分钟）

1. 访问 https://github.com/new
2. 填写信息：
   - Repository name: `ai-daily-news`
   - Description: `AI每日动态追踪网页`
   - 选择 **Public**（公开，这样团队才能访问）
   - 不要勾选任何初始化选项
3. 点击 **Create repository**

### 第2步：推送代码到GitHub（1分钟）

在终端执行以下命令（将YOUR_USERNAME替换为您的GitHub用户名）：

```bash
cd /Users/yijiazhu/WorkBuddy/20260312135416
git remote add origin https://github.com/YOUR_USERNAME/ai-daily-news.git
git branch -M main
git push -u origin main
```

### 第3步：部署到Vercel（2分钟）

1. 访问 https://vercel.com
2. 点击 **Sign Up**，使用GitHub账号登录
3. 点击 **New Project**
4. 选择您的 `ai-daily-news` 仓库
5. 点击 **Import**
6. 点击 **Deploy**
7. 等待1-2分钟，部署完成！

### 第4步：分享给团队（1分钟）

部署成功后，Vercel会提供一个链接，例如：
```
https://ai-daily-news.vercel.app
```

将这个链接发送给团队成员，他们就可以在任何地方访问了！

## 🌟 备选方案：GitHub Pages

如果GitHub Pages更符合您的需求：

### 部署步骤

1. 完成"快速部署指南"的第1步和第2步
2. 在GitHub仓库页面点击 **Settings**
3. 在左侧菜单点击 **Pages**
4. 在 **Source** 中选择：
   - Branch: `main`
   - Folder: `/ (root)`
5. 点击 **Save**
6. 等待1-2分钟

### 访问链接

访问：`https://YOUR_USERNAME.github.io/ai-daily-news/`

## 🔄 自动更新部署（可选）

如果您希望数据更新后自动部署到网页：

### 创建自动更新脚本

创建文件 `auto-update-and-deploy.sh`：

```bash
#!/bin/bash

echo "开始更新AI新闻数据..."

# 更新数据
python3 update_ai_news.py

if [ $? -ne 0 ]; then
    echo "数据更新失败，退出"
    exit 1
fi

echo "数据更新成功，开始部署..."

# 提交并推送
git add data.js
git commit -m "Auto-update: AI news data $(date +'%Y-%m-%d %H:%M:%S')"
git push

if [ $? -ne 0 ]; then
    echo "推送失败，退出"
    exit 1
fi

echo "部署完成！"
```

### 设置可执行权限

```bash
chmod +x auto-update-and-deploy.sh
```

### 测试脚本

```bash
./auto-update-and-deploy.sh
```

### 设置定时任务

```bash
crontab -e

# 添加以下行（每天早上8点自动更新并部署）
0 8 * * * cd /Users/yijiazhu/WorkBuddy/20260312135416 && ./auto-update-and-deploy.sh
```

## 📱 移动端访问

团队成员可以在任何设备上访问：
- ✅ 电脑浏览器（Chrome、Firefox、Safari、Edge）
- ✅ 手机浏览器（iOS Safari、Android Chrome）
- ✅ 平板电脑

## 🔒 关于访问权限

### 公开访问
- **GitHub Pages**：完全公开，任何人都可以访问
- **Vercel**：完全公开，任何人都可以访问
- **Netlify**：完全公开，任何人都可以访问

### 如果需要限制访问
可以考虑以下方案：
1. 添加密码保护
2. 使用私有仓库（需要团队成员有GitHub账号）
3. 使用服务器端认证

## 💡 使用建议

### 给团队成员的说明

1. **保存链接**：将网页链接保存到浏览器书签
2. **定期查看**：每天查看最新AI动态
3. **分享反馈**：如果发现有用资讯，可以分享给团队

### 网页使用
- 点击页面底部的"刷新内容"按钮可以手动刷新
- 更新时间显示在页面顶部
- 卡片可以点击查看详情（如果链接有效）

## 🆘 常见问题

### Q: 部署后看不到数据？
A: 等待2-3分钟让CDN缓存刷新，或者清除浏览器缓存后重试。

### Q: 如何更新数据？
A:
- 手动更新：运行 `python3 update_ai_news.py`，然后 `git push`
- 自动更新：使用上面的自动更新脚本

### Q: 可以更改网页样式吗？
A: 可以！编辑 `styles.css` 文件，提交后重新部署即可。

### Q: 添加新的数据源？
A: 编辑 `update_ai_news.py`，添加新的关键词或API调用。

### Q: 网页加载慢？
A: Vercel有全球CDN，速度很快。如果还慢，可能是网络问题。

## 📞 需要帮助？

如果遇到问题：
1. 查看部署平台的日志
2. 检查文件是否正确推送
3. 确认GitHub仓库是公开的

---

**祝您使用愉快！** 🎉

部署成功后，您就可以将链接分享给团队成员了。他们可以在任何地方、任何设备上访问这个网页，查看最新的AI动态。
