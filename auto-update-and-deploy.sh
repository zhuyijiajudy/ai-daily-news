#!/bin/bash

# AI每日动态 - 自动更新并部署脚本
# 此脚本会更新数据并推送到GitHub，触发自动部署

echo "============================================================"
echo "AI每日动态 - 自动更新并部署"
echo "执行时间: $(date +'%Y-%m-%d %H:%M:%S')"
echo "============================================================"

# 进入项目目录
cd "$(dirname "$0")"

# 检查Python是否存在
if ! command -v python3 &> /dev/null; then
    echo "错误: python3 未找到"
    exit 1
fi

# 更新数据
echo ""
echo "步骤 1/3: 更新AI新闻数据..."
python3 update_ai_news.py

if [ $? -ne 0 ]; then
    echo "❌ 数据更新失败，退出"
    exit 1
fi

echo "✅ 数据更新成功"

# 检查是否有更改
if git diff --quiet data.js; then
    echo ""
    echo "ℹ️  数据文件没有变化，无需更新部署"
    echo "============================================================"
    exit 0
fi

# 提交更改
echo ""
echo "步骤 2/3: 提交更改到Git..."
git add data.js
git commit -m "Auto-update: AI news data - $(date +'%Y-%m-%d %H:%M:%S')"

if [ $? -ne 0 ]; then
    echo "❌ Git提交失败，退出"
    exit 1
fi

echo "✅ Git提交成功"

# 推送到GitHub
echo ""
echo "步骤 3/3: 推送到GitHub..."
git push

if [ $? -ne 0 ]; then
    echo "❌ Git推送失败，请检查网络连接或GitHub配置"
    exit 1
fi

echo "✅ Git推送成功"

# 完成
echo ""
echo "============================================================"
echo "✅ 更新和部署完成！"
echo ""
echo "预计在1-2分钟后，网页将显示最新数据"
echo "Vercel/GitHub Pages 会自动检测到更新并重新部署"
echo ""
echo "团队成员可以刷新网页查看最新AI动态"
echo "============================================================"

exit 0
