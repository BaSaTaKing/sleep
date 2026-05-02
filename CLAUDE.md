# 健康睡眠数据系统

基于 Django 的睡眠健康数据分析平台，包含睡眠数据记录、机器学习预测（质量与效率）、社区功能和小红书风格可视化仪表盘。

## 技术栈
- **后端**：Python + Django 2.0.2
- **数据库**：MySQL (health_web3，使用 PyMySQL，默认 root/root，端口 3306)
- **前端**：Django Templates + Vue.js + Element Plus（部分 SPA 页面）
- **机器学习**：scikit-learn、XGBoost、LightGBM、KMeans、DBSCAN（集成学习 + 聚类）
- **可视化**：ECharts

## 常用命令
```bash
# 启动开发服务器
python manage.py runserver

# 数据库迁移
python manage.py makemigrations
python manage.py migrate

# 训练机器学习模型
python ml_models/train_model.py                  # 睡眠质量预测模型
python ml_models/train_efficiency_model.py      # 睡眠效率预测模型

# 导入初始睡眠数据
python 爬虫/spider.py


#项目结构

health_management/ — 项目级配置 (settings.py) 和根路由 (urls.py)

app/ — 核心业务模块（包含自定义认证、健康指标、用户动态、社区评论）

sleep_analysis/ — 睡眠质量机器学习预测 API 及 Vue 界面

efficiency_analysis/ — 睡眠效率机器学习预测 API 及 Vue 界面

ml_models/ — 模型训练脚本及输出的 .pkl 模型文件

templates/ & static/ — 服务端渲染的 HTML 模板和静态资源

zfirst/ — 废弃的早期实验模块（切勿在此目录修改或增加逻辑）

#编码规范

所有用户界面文本和模型 verbose_name 必须使用中文。
获取请求参数或字典值时，必须使用 app/views.py 中定义的 safe_get() 函数，禁止直接 .get() 或 [] 取值以避免 None/空字符串崩溃。
时间展示必须手动加上 datetime.timedelta(hours=8) 转换为北京时间（UTC+8）。
app/models.py 中的生理/数值数据字段继续使用 CharField，禁止改为 IntegerField/FloatField（保证历史数据兼容）。
ML 模型通过 joblib.load() 在模块全局加载，预测视图必须判断模型是否为 None，并返回合理默认值。

#注意事项（核心）

项目使用自定义 Session 认证（request.session['username']） + UserMiddleware，严禁引入或混用 Django 原生 Auth 系统。
CSRF 保护已在 settings 中禁用。
sleep_analysis 和 efficiency_analysis 中的 get_current_user() 函数必须保持同步修改。
修改认证、中间件、数据库查询或 ML 预测相关代码前，必须先说明潜在影响并让我确认。

 #Git 使用规范

提交信息必须使用英文，严格遵循 Conventional Commits 格式：type(scope): description
常用类型：feat、fix、refactor、docs、test、chore
示例：fix(views): resolve NoneType error in safe_get()
新功能或重要修改必须新建分支，分支命名格式：feature/xxx、fix/xxx、refactor/xxx
每次提交前先生成 commit message 并让我确认。
优先小步提交，避免大范围一次性修改。

#注意事项（禁止事项）

prisma/migrations/ 等迁移文件相关操作请严格按命令执行（本项目为 Django makemigrations）。
任何涉及密钥、数据库连接、认证逻辑的修改，必须提前提示安全风险。
修改代码前先说明思路，存在多种方案时优先列出选项供我选择。