# 导入所有工具模块以触发注册
from app.tools.encoder import base64, url_encode, hash
from app.tools.formatter import json_formatter, xml_formatter, sql_formatter, html_formatter
from app.tools.text import prompt_compress, diff
