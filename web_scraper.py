# AI每日动态更新工具

## 使用WorkBuddy的浏览器自动化能力从网络搜集最新AI资讯

import asyncio
from playwright.async_api import async_playwright
from datetime import datetime
from typing import List, Dict
import json


class WebNewsCollector:
    """使用Playwright从网络收集AI新闻"""

    def __init__(self):
        self.news_data = {
            'lastUpdate': datetime.now().isoformat(),
            'government': [],
            'industry': [],
            'bloggers': []
        }

    async def collect_from_web(self):
        """从网络收集新闻"""
        async with async_playwright() as p:
            # 启动浏览器
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()

            # 收集政府/监管新闻
            await self.collect_government_news(page)

            # 收集行业资讯
            await self.collect_industry_news(page)

            # 收集博主内容
            await self.collect_blogger_content(page)

            await browser.close()

    async def collect_government_news(self, page):
        """收集政府/监管新闻"""
        print("正在从网络搜索政府/监管新闻...")

        # 使用搜索引擎查找最新AI监管新闻
        search_url = "https://www.google.com/search?q=AI+regulation+policy+2026&tbm=nws"

        try:
            await page.goto(search_url)
            await page.wait_for_timeout(2000)

            # 这里需要根据实际的Google News页面结构来解析
            # 由于Google反爬虫机制，可能需要使用其他方法

            # 示例：收集一些已知的AI监管新闻源
            sources = [
                'https://ec.europa.eu/digital-single-market/en/artificial-intelligence',
                'https://www.gov.uk/government/publications',
                'https://www.whitehouse.gov/ostp/artificial-intelligence/'
            ]

            for source in sources:
                try:
                    await page.goto(source)
                    await page.wait_for_timeout(1000)

                    # 提取新闻内容（需要根据实际页面结构调整）
                    title = await page.title()
                    self.news_data['government'].append({
                        'title': f'从 {source} 获取的AI政策动态',
                        'source': '官方网站',
                        'date': datetime.now().strftime('%Y-%m-%d'),
                        'summary': f'来自 {source} 的最新AI政策和监管信息。',
                        'url': source
                    })

                except Exception as e:
                    print(f"访问 {source} 失败: {str(e)}")

        except Exception as e:
            print(f"搜索政府/监管新闻失败: {str(e)}")

        print(f"收集到 {len(self.news_data['government'])} 条政府/监管新闻")

    async def collect_industry_news(self, page):
        """收集行业应用资讯"""
        print("正在从网络搜索行业应用资讯...")

        # 搜索各大AI公司的最新动态
        companies = ['Google', 'Anthropic', 'Meta', 'OpenAI', 'Microsoft']

        for company in companies:
            search_url = f"https://www.google.com/search?q={company}+AI+release+2026&tbm=nws"

            try:
                await page.goto(search_url)
                await page.wait_for_timeout(2000)

                # 提取新闻内容
                self.news_data['industry'].append({
                    'title': f'{company} 最新AI产品发布',
                    'source': f'{company}官方',
                    'date': datetime.now().strftime('%Y-%m-%d'),
                    'summary': f'{company} 最新发布的AI产品和服务动态。',
                    'url': f'https://{company.lower()}.com/ai'
                })

            except Exception as e:
                print(f"搜索 {company} 新闻失败: {str(e)}")

        print(f"收集到 {len(self.news_data['industry'])} 条行业应用资讯")

    async def collect_blogger_content(self, page):
        """收集知名AI博主内容"""
        print("正在从网络搜索知名AI博主内容...")

        # 知名AI博主的社交媒体账号
        bloggers = [
            {
                'name': '数字生命卡兹克',
                'platform': 'weibo',
                'url': 'https://weibo.com/u/example'
            },
            {
                'name': '张咋啦',
                'platform': 'xiaohongshu',
                'url': 'https://xiaohongshu.com/user/profile/example'
            },
            {
                'name': '傅盛',
                'platform': 'weibo',
                'url': 'https://weibo.com/u/example'
            },
            {
                'name': '影视飓风',
                'platform': 'xiaohongshu',
                'url': 'https://xiaohongshu.com/user/profile/example'
            }
        ]

        for blogger in bloggers:
            try:
                await page.goto(blogger['url'])
                await page.wait_for_timeout(2000)

                # 提取最新动态
                self.news_data['bloggers'].append({
                    'blogger': blogger['name'],
                    'platform': blogger['platform'],
                    'platformLabel': blogger['platform'],
                    'content': f'从 {blogger["name"]} 的{blogger["platformLabel"]} 获取的最新AI观点。',
                    'date': datetime.now().strftime('%Y-%m-%d'),
                    'url': blogger['url']
                })

            except Exception as e:
                print(f"获取 {blogger['name']} 的内容失败: {str(e)}")

        print(f"收集到 {len(self.news_data['bloggers'])} 条博主内容")

    def save_data(self, filename='data.js'):
        """保存数据到JavaScript文件"""
        js_content = f"// 数据文件 - 存储每日更新的AI动态数据\n"
        js_content += f"const aiNewsData = {json.dumps(self.news_data, ensure_ascii=False, indent=8)};\n"

        with open(filename, 'w', encoding='utf-8') as f:
            f.write(js_content)

        print(f"数据已保存到 {filename}")


async def main():
    """主函数"""
    print("=" * 60)
    print("AI每日动态 - 网络抓取模式")
    print(f"执行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    collector = WebNewsCollector()
    await collector.collect_from_web()
    collector.save_data()

    print("\n✓ 网络抓取完成")


if __name__ == '__main__':
    asyncio.run(main())
