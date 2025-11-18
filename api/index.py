import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# 设置环境变量，让app.py知道这是Vercel环境
os.environ['VERCEL'] = '1'

# 导入原始Flask应用
try:
    from app import app
    
    # 确保模板和静态文件路径正确
    app.template_folder = str(project_root / 'templates')
    app.static_folder = str(project_root / 'static')
    
    # 验证路径存在
    if not (project_root / 'templates').exists():
        print(f"Warning: templates directory not found at {project_root / 'templates'}")
    if not (project_root / 'static').exists():
        print(f"Warning: static directory not found at {project_root / 'static'}")
        
except ImportError as e:
    # 如果导入失败，创建一个简单的错误页面
    from flask import Flask
    app = Flask(__name__)
    
    @app.route('/')
    def error():
        return f"""
        <html>
        <body>
        <h1>Import Error</h1>
        <p>Failed to import app: {str(e)}</p>
        <p>Project root: {project_root}</p>
        <p>Python path: {sys.path}</p>
        <p>Files in project root: {list(project_root.iterdir()) if project_root.exists() else 'Directory not found'}</p>
        </body>
        </html>
        """

# Vercel需要这个变量名
handler = app

# 为了兼容性，也导出app
if __name__ == '__main__':
    app.run(debug=True)