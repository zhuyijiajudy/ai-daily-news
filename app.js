// 主应用逻辑文件
let currentData = null;

// 初始化页面
document.addEventListener('DOMContentLoaded', function() {
    loadAllNews();
});

// 加载所有新闻板块
function loadAllNews() {
    showLoadingState();

    try {
        currentData = aiNewsData;
        updateLastUpdateTime();
        renderGovernmentNews();
        renderIndustryNews();
        renderBloggerNews();
    } catch (error) {
        console.error('加载新闻数据失败:', error);
        showErrorState('加载新闻数据失败，请刷新重试');
    }
}

// 显示加载状态
function showLoadingState() {
    const containers = [
        'government-container',
        'industry-container',
        'blogger-container'
    ];

    containers.forEach(id => {
        const container = document.getElementById(id);
        if (container) {
            container.innerHTML = '<div class="loading">正在加载最新内容...</div>';
        }
    });
}

// 显示错误状态
function showErrorState(message) {
    const containers = [
        'government-container',
        'industry-container',
        'blogger-container'
    ];

    containers.forEach(id => {
        const container = document.getElementById(id);
        if (container) {
            container.innerHTML = `<div class="error">${message}</div>`;
        }
    });
}

// 更新最后更新时间
function updateLastUpdateTime() {
    const updateTimeElement = document.getElementById('lastUpdate');
    if (updateTimeElement && currentData && currentData.lastUpdate) {
        const updateTime = new Date(currentData.lastUpdate);
        const options = { year: 'numeric', month: 'long', day: 'numeric', hour: '2-digit', minute: '2-digit' };
        updateTimeElement.textContent = updateTime.toLocaleDateString('zh-CN', options);
    }
}

// 渲染政府/监管新闻
function renderGovernmentNews() {
    const container = document.getElementById('government-container');
    if (!container || !currentData || !currentData.government) {
        return;
    }

    if (currentData.government.length === 0) {
        container.innerHTML = '<div class="loading">暂无政府/监管新闻</div>';
        return;
    }

    container.innerHTML = currentData.government.map(news => `
        <div class="news-card">
            <h3 class="news-title">${news.title}</h3>
            <div class="news-meta">
                <span>${news.date}</span>
                <span class="news-source">${news.source}</span>
            </div>
            <p class="news-summary">${news.summary}</p>
        </div>
    `).join('');
}

// 渲染行业应用资讯
function renderIndustryNews() {
    const container = document.getElementById('industry-container');
    if (!container || !currentData || !currentData.industry) {
        return;
    }

    if (currentData.industry.length === 0) {
        container.innerHTML = '<div class="loading">暂无行业应用资讯</div>';
        return;
    }

    container.innerHTML = currentData.industry.map(news => `
        <div class="news-card">
            <h3 class="news-title">${news.title}</h3>
            <div class="news-meta">
                <span>${news.date}</span>
                <span class="news-source">${news.source}</span>
            </div>
            <p class="news-summary">${news.summary}</p>
        </div>
    `).join('');
}

// 渲染知名AI博主内容
function renderBloggerNews() {
    const container = document.getElementById('blogger-container');
    if (!container || !currentData || !currentData.bloggers) {
        return;
    }

    if (currentData.bloggers.length === 0) {
        container.innerHTML = '<div class="loading">暂无博主内容</div>';
        return;
    }

    container.innerHTML = currentData.bloggers.map(post => `
        <div class="news-card blogger-card">
            <div class="blogger-name">
                ${post.blogger}
                <span class="platform ${post.platform}">${post.platformLabel}</span>
            </div>
            <div class="news-meta">
                <span>${post.date}</span>
            </div>
            <p class="news-summary">${post.content}</p>
        </div>
    `).join('');
}

// 从外部API更新数据（预留接口，用于未来的自动化更新）
async function updateNewsFromAPI() {
    try {
        // 这里可以添加实际的API调用
        // const response = await fetch('YOUR_API_ENDPOINT');
        // const newData = await response.json();

        // 临时使用模拟数据
        console.log('API更新功能待实现');
        return null;
    } catch (error) {
        console.error('从API更新数据失败:', error);
        return null;
    }
}

// 数据更新函数（供自动化脚本调用）
function updateNewsData(newData) {
    if (newData && newData.government && newData.industry && newData.bloggers) {
        currentData = {
            lastUpdate: new Date().toISOString(),
            government: newData.government,
            industry: newData.industry,
            bloggers: newData.bloggers
        };

        // 重新渲染所有板块
        updateLastUpdateTime();
        renderGovernmentNews();
        renderIndustryNews();
        renderBloggerNews();

        console.log('数据更新成功');
        return true;
    }
    return false;
}

// 导出函数供外部调用
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { updateNewsData, loadAllNews };
}
