# 工具集设计

## 1. 工具分类

```
工具箱
├── 编码转换
│   ├── Base64 编码/解码
│   ├── URL 编码/解码
│   ├── MD5/SHA 哈希
│   └── 数字进制转换 (2/8/10/16)
├── 格式化
│   ├── JSON 格式化/压缩
│   ├── XML 格式化
│   ├── SQL 格式化
│   └── HTML 格式化/压缩
├── 文本处理
│   ├── 正则表达式测试
│   ├── 文本对比 (Diff)
│   └── CSV 转 JSON
├── 开发工具
│   ├── JWT 解码
│   ├── URL 解析
│   ├── Cron 表达式生成/解析
│   └── 端口扫描
├── 转换器
│   ├── Unix 时间戳转换
│   ├── 颜色格式转换 (RGB/HEX/HSL)
│   └── UUID 生成
└── 生成器
    ├── 二维码生成/解析
    ├── 验证码生成
    └── 随机密码生成
```

---

## 2. 工具列表

### 2.1 编码转换

#### 2.1.1 Base64 编码/解码
- **ID**: `base64`
- **名称**: Base64 编码/解码
- **描述**: 对字符串进行 Base64 编码或解码
- **图标**: `🔤`

#### 2.1.2 URL 编码/解码
- **ID**: `url-encode`
- **名称**: URL 编码/解码
- **描述**: 对 URL 特殊字符进行编码或解码
- **图标**: `🔗`

#### 2.1.3 MD5/SHA 哈希
- **ID**: `hash`
- **名称**: 哈希计算
- **描述**: 计算字符串的 MD5、SHA1、SHA256、SHA512 哈希值
- **图标**: `#️⃣`

#### 2.1.4 数字进制转换
- **ID**: `radix`
- **名称**: 进制转换
- **描述**: 在 2/8/10/16 进制之间转换数字
- **图标**: `🔢`

---

### 2.2 格式化

#### 2.2.1 JSON 格式化/压缩
- **ID**: `json`
- **名称**: JSON 格式化
- **描述**: 格式化或压缩 JSON 字符串，支持语法检查
- **图标**: `{ }`

#### 2.2.2 XML 格式化
- **ID**: `xml`
- **名称**: XML 格式化
- **描述**: 格式化或压缩 XML 字符串
- **图标**: `</>`

#### 2.2.3 SQL 格式化
- **ID**: `sql`
- **名称**: SQL 格式化
- **描述**: 格式化 SQL 查询语句
- **图标**: `🗃️`

#### 2.2.4 HTML 格式化/压缩
- **ID**: `html`
- **名称**: HTML 格式化
- **描述**: 格式化或压缩 HTML 代码
- **图标**: `📄`

---

### 2.3 文本处理

#### 2.3.1 正则表达式测试
- **ID**: `regex`
- **名称**: 正则表达式测试
- **描述**: 测试正则表达式，查看匹配结果和分组
- **图标**: `🎯`

#### 2.3.2 文本对比 (Diff)
- **ID**: `diff`
- **名称**: 文本对比
- **描述**: 对比两段文本的差异，高亮显示
- **图标**: `📝`

#### 2.3.3 CSV 转 JSON
- **ID**: `csv-json`
- **名称**: CSV 转 JSON
- **描述**: 将 CSV 格式转换为 JSON 数组
- **图标**: `📊`

---

### 2.4 开发工具

#### 2.4.1 JWT 解码
- **ID**: `jwt`
- **名称**: JWT 解码
- **描述**: 解析 JWT Token，查看 Header 和 Payload（不解密签名）
- **图标**: `🎫`

#### 2.4.2 URL 解析
- **ID**: `url-parse`
- **名称**: URL 解析
- **描述**: 解析 URL 各组成部分（协议、主机、参数等）
- **图标**: `🔍`

#### 2.4.3 Cron 表达式生成/解析
- **ID**: `cron`
- **名称**: Cron 表达式
- **描述**: 生成或解析 Cron 表达式，查看下次执行时间
- **图标**: `⏰`

#### 2.4.4 端口扫描
- **ID**: `port-scan`
- **名称**: 端口扫描
- **描述**: 扫描指定主机的端口开放情况
- **图标**: `🚪`

---

### 2.5 转换器

#### 2.5.1 Unix 时间戳转换
- **ID**: `timestamp`
- **名称**: 时间戳转换
- **描述**: 在 Unix 时间戳和可读时间之间转换
- **图标**: `🕐`

#### 2.5.2 颜色格式转换
- **ID**: `color`
- **名称**: 颜色转换
- **描述**: 在 RGB、HEX、HSL、HSV 之间转换颜色值
- **图标**: `🎨`

#### 2.5.3 UUID 生成
- **ID**: `uuid`
- **名称**: UUID 生成
- **描述**: 生成符合标准的 UUID v4
- **图标**: `🆔`

---

### 2.6 生成器

#### 2.6.1 二维码生成/解析
- **ID**: `qrcode`
- **名称**: 二维码
- **描述**: 生成或解析二维码
- **图标**: `📱`

#### 2.6.2 验证码生成
- **ID**: `captcha`
- **名称**: 验证码生成
- **描述**: 生成图形验证码图片
- **图标**: `🔐`

#### 2.6.3 随机密码生成
- **ID**: `password`
- **名称**: 密码生成
- **描述**: 生成随机安全密码，支持自定义长度和字符集
- **图标**: `🔑`

---

## 3. 工具元数据规范

```json
{
  "id": "base64",
  "name": "Base64 编码/解码",
  "nameEn": "Base64 Encode/Decode",
  "description": "对字符串进行 Base64 编码或解码",
  "icon": "🔤",
  "category": {
    "primary": "编码转换",
    "secondary": "Base64"
  },
  "version": "1.0.0",
  "author": "",
  "tags": ["编码", "转换", "Base64"],
  "inputs": [
    {
      "name": "action",
      "type": "options",
      "label": "操作",
      "required": true,
      "options": [
        { "value": "encode", "label": "编码" },
        { "value": "decode", "label": "解码" }
      ],
      "default": "encode"
    },
    {
      "name": "content",
      "type": "text",
      "label": "输入内容",
      "required": true,
      "placeholder": "请输入要处理的内容"
    }
  ],
  "outputs": [
    {
      "name": "result",
      "type": "text",
      "label": "结果"
    }
  ],
  "options": [
    {
      "name": "urlSafe",
      "type": "boolean",
      "label": "URL 安全模式",
      "default": false
    }
  ],
  "settings": {
    "cacheable": false,
    "async": false,
    "clientOnly": true
  }
}
```

### 字段说明

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| id | string | 是 | 工具唯一标识，英文小写，kebab-case |
| name | string | 是 | 工具中文名称 |
| nameEn | string | 否 | 工具英文名称 |
| description | string | 是 | 工具功能描述 |
| icon | string | 是 | 工具图标（emoji） |
| category.primary | string | 是 | 一级分类 |
| category.secondary | string | 否 | 二级分类 |
| version | string | 是 | 工具版本号 |
| author | string | 否 | 工具作者 |
| tags | string[] | 否 | 标签，用于搜索 |
| inputs | Input[] | 是 | 输入参数定义 |
| outputs | Output[] | 是 | 输出结果定义 |
| options | Option[] | 否 | 高级选项定义 |
| settings | Settings | 是 | 工具配置 |

---

## 4. 输入输出类型定义

### 4.1 text (文本输入)
```json
{
  "name": "content",
  "type": "text",
  "label": "输入内容",
  "required": true,
  "placeholder": "请输入文本",
  "multiline": true,
  "minLength": 0,
  "maxLength": 1000000,
  "spellcheck": false
}
```

| 属性 | 类型 | 说明 |
|------|------|------|
| name | string | 字段名 |
| type | "text" | 类型标识 |
| label | string | 显示标签 |
| required | boolean | 是否必填 |
| placeholder | string | 占位提示 |
| multiline | boolean | 是否多行 |
| minLength | number | 最小长度 |
| maxLength | number | 最大长度 |
| spellcheck | boolean | 是否启用拼写检查 |

### 4.2 file (文件输入)
```json
{
  "name": "file",
  "type": "file",
  "label": "上传文件",
  "required": true,
  "accept": [".json", ".txt"],
  "maxSize": 10485760
}
```

| 属性 | 类型 | 说明 |
|------|------|------|
| name | string | 字段名 |
| type | "file" | 类型标识 |
| label | string | 显示标签 |
| required | boolean | 是否必填 |
| accept | string[] | 接受的扩展名 |
| maxSize | number | 最大文件大小(字节) |

### 4.3 options (选项选择)
```json
{
  "name": "action",
  "type": "options",
  "label": "操作类型",
  "required": true,
  "options": [
    { "value": "encode", "label": "编码" },
    { "value": "decode", "label": "解码" }
  ],
  "default": "encode"
}
```

| 属性 | 类型 | 说明 |
|------|------|------|
| name | string | 字段名 |
| type | "options" | 类型标识 |
| label | string | 显示标签 |
| required | boolean | 是否必填 |
| options | Option[] | 选项列表 |
| default | string | 默认值 |

### 4.4 kv (键值对)
```json
{
  "name": "headers",
  "type": "kv",
  "label": "请求头",
  "required": false,
  "keyPlaceholder": "键",
  "valuePlaceholder": "值",
  "addButtonText": "添加参数"
}
```

| 属性 | 类型 | 说明 |
|------|------|------|
| name | string | 字段名 |
| type | "kv" | 类型标识 |
| label | string | 显示标签 |
| required | boolean | 是否必填 |
| keyPlaceholder | string | 键占位符 |
| valuePlaceholder | string | 值占位符 |
| addButtonText | string | 添加按钮文本 |

### 4.5 boolean (布尔开关)
```json
{
  "name": "urlSafe",
  "type": "boolean",
  "label": "URL 安全模式",
  "default": false
}
```

### 4.6 number (数字输入)
```json
{
  "name": "length",
  "type": "number",
  "label": "密码长度",
  "required": true,
  "min": 8,
  "max": 128,
  "default": 16
}
```

### 4.7 Output 输出类型

```json
{
  "name": "result",
  "type": "text",
  "label": "结果",
  "copyable": true,
  "downloadable": false
}
```

| 属性 | 类型 | 说明 |
|------|------|------|
| name | string | 输出标识 |
| type | "text" \| "html" \| "file" \| "image" | 输出类型 |
| label | string | 显示标签 |
| copyable | boolean | 是否可复制 |
| downloadable | boolean | 是否可下载 |

---

## 5. 工具优先级

### 第一批 (P0 - 核心工具) v1.0.0
实现日常最高频工具，优先完成：

| 工具 | ID | 理由 |
|------|-----|------|
| Base64 编码/解码 | `base64` | 最高频，API开发必需 |
| JSON 格式化/压缩 | `json` | 开发必备，调试神器 |
| URL 编码/解码 | `url-encode` | 最高频之一 |
| 正则表达式测试 | `regex` | 开发必备 |
| 时间戳转换 | `timestamp` | 前后端开发常用 |
| 颜色格式转换 | `color` | 前端开发常用 |

### 第二批 (P1 - 重要工具) v1.1.0
提升工具箱完整性：

| 工具 | ID | 理由 |
|------|-----|------|
| MD5/SHA 哈希 | `hash` | 常用哈希计算 |
| SQL 格式化 | `sql` | 数据库开发常用 |
| XML 格式化 | `xml` | 配置文件处理 |
| HTML 格式化 | `html` | 前端开发常用 |
| JWT 解码 | `jwt` | API开发必备 |
| 随机密码生成 | `password` | 安全相关 |
| UUID 生成 | `uuid` | 开发常用 |

### 第三批 (P2 - 扩展工具) v1.2.0
丰富工具箱功能：

| 工具 | ID | 理由 |
|------|-----|------|
| 文本对比 | `diff` | 代码审查、文档对比 |
| Cron 表达式 | `cron` | 定时任务配置 |
| CSV 转 JSON | `csv-json` | 数据转换 |
| URL 解析 | `url-parse` | 网络相关开发 |
| 二维码生成/解析 | `qrcode` | 通用工具 |
| 进制转换 | `radix` | 开发辅助 |

### 第四批 (P3 - 高级工具) v1.3.0
高级功能工具：

| 工具 | ID | 理由 |
|------|-----|------|
| 验证码生成 | `captcha` | 登录功能相关 |
| 端口扫描 | `port-scan` | 网络诊断 |
| 文本对比增强 | `diff` | 高级diff功能 |

---

## 附录：工具配置示例

### 完整工具配置示例

```json
{
  "id": "json",
  "name": "JSON 格式化",
  "nameEn": "JSON Formatter",
  "description": "格式化或压缩 JSON 字符串，支持语法检查和错误提示",
  "icon": "{ }",
  "category": {
    "primary": "格式化",
    "secondary": "JSON"
  },
  "version": "1.0.0",
  "author": "",
  "tags": ["JSON", "格式化", "压缩", "美化"],
  "inputs": [
    {
      "name": "action",
      "type": "options",
      "label": "操作",
      "required": true,
      "options": [
        { "value": "format", "label": "格式化" },
        { "value": "minify", "label": "压缩" }
      ],
      "default": "format"
    },
    {
      "name": "content",
      "type": "text",
      "label": "JSON 内容",
      "required": true,
      "placeholder": "粘贴 JSON 字符串...",
      "multiline": true
    }
  ],
  "outputs": [
    {
      "name": "result",
      "type": "text",
      "label": "结果",
      "copyable": true,
      "downloadable": true,
      "fileName": "output.json"
    },
    {
      "name": "error",
      "type": "text",
      "label": "错误信息",
      "copyable": true
    }
  ],
  "options": [
    {
      "name": "indent",
      "type": "number",
      "label": "缩进空格",
      "min": 0,
      "max": 8,
      "default": 2
    },
    {
      "name": "sortKeys",
      "type": "boolean",
      "label": "按键排序",
      "default": false
    }
  ],
  "settings": {
    "cacheable": false,
    "async": false,
    "clientOnly": true
  }
}
```
